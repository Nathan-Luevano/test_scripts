Attribute VB_Name = "ArcfieldDashboards"
Option Explicit

' ============================================================================
' Arcfield Financial Dashboards
'
' Data dependency: "GL with all data" only.
'
' Creates/recreates:
'   1. Weekly Financial Dashboard
'   2. Person Analytics Dashboard
'   3. Weekly Dashboard Data   (very hidden helper table)
'   4. Person Dashboard Data   (very hidden helper table)
'
' Primary filters are native Excel slicers and support multi-select. Project ID is the project filter.
' Forecast Method and Revenue Basis use clickable scenario buttons. Assumed ROS is editable.
'
' Run: BuildArcfieldDashboards
' ============================================================================

Private Const SOURCE_SHEET As String = "GL with all data"
Private Const WEEKLY_DASHBOARD As String = "Weekly Financial Dashboard"
Private Const PERSON_DASHBOARD As String = "Person Analytics Dashboard"
Private Const WEEKLY_MODEL_SHEET As String = "Weekly Dashboard Data"
Private Const PERSON_MODEL_SHEET As String = "Person Dashboard Data"
Private Const WEEKLY_TABLE_NAME As String = "tblWeeklyDashboardData"
Private Const PERSON_TABLE_NAME As String = "tblPersonDashboardData"

Private mNavy As Long
Private mBlue As Long
Private mBlueMid As Long
Private mCyan As Long
Private mBlueLight As Long
Private mBluePale As Long
Private mWhite As Long
Private mText As Long
Private mMuted As Long
Private mBorder As Long
Private mRed As Long
Private mSlate As Long
Private mInputBlue As Long

Private Const DEBUG_SHEET As String = "Dashboard Build Log"
Private mStage As String
Private mDebugRow As Long
Private mDebugSheet As Worksheet

Public Sub BuildArcfieldDashboards()
    Dim wb As Workbook
    Dim wsSource As Worksheet
    Dim wsWeeklyModel As Worksheet
    Dim wsPersonModel As Worksheet
    Dim wsWeekly As Worksheet
    Dim wsPerson As Worksheet
    Dim loWeekly As ListObject
    Dim loPerson As ListObject

    Dim oldCalc As XlCalculation
    Dim oldScreen As Boolean
    Dim oldEvents As Boolean
    Dim oldAlerts As Boolean
    Dim oldStatus As Variant
    Dim buildSucceeded As Boolean

    buildSucceeded = False
    On Error GoTo CleanFail

    Set wb = ThisWorkbook
    InitColors
    BeginDebugLog wb
    SetStage "Initialize", "Starting dashboard build"
    If wb.FileFormat = xlOpenXMLWorkbook Then
        LogTrace "WARNING: workbook is .xlsx (FileFormat 51). Save as .xlsm to retain VBA and scenario-button macros after closing Excel."
    End If

    oldCalc = Application.Calculation
    oldScreen = Application.ScreenUpdating
    oldEvents = Application.EnableEvents
    oldAlerts = Application.DisplayAlerts
    oldStatus = Application.StatusBar

    Application.ScreenUpdating = False
    Application.EnableEvents = False
    Application.DisplayAlerts = False
    Application.Calculation = xlCalculationManual
    Application.StatusBar = "Building Arcfield dashboards..."

    SetStage "Source validation", "Locating GL with all data"
    Set wsSource = GetWorksheetIfExists(wb, SOURCE_SHEET)
    If wsSource Is Nothing Then
        Err.Raise vbObjectError + 1000, , "Required worksheet '" & SOURCE_SHEET & "' was not found."
    End If

    Dim lastRow As Long, lastCol As Long
    lastRow = LastUsedRow(wsSource)
    lastCol = LastUsedColumn(wsSource)
    If lastRow < 2 Or lastCol < 1 Then
        Err.Raise vbObjectError + 1001, , "Worksheet '" & SOURCE_SHEET & "' contains no GL data rows."
    End If

    Dim data As Variant
    SetStage "Source read", "Loading GL rows into memory"
    data = wsSource.Range(wsSource.Cells(1, 1), wsSource.Cells(lastRow, lastCol)).Value2

    Dim idxFY As Long, idxPeriod As Long, idxSubperiod As Long
    Dim idxProjectID As Long, idxProjectName As Long, idxPersonName As Long
    Dim idxHours As Long, idxAmount As Long, idxTotalExpense As Long
    Dim idxJournal As Long, idxAccountL1 As Long

    SetStage "Header mapping", "Mapping required GL columns"
    idxFY = FindHeaderIndex(data, "Fiscal Year")
    idxPeriod = FindHeaderIndex(data, "Period")
    idxSubperiod = FindHeaderIndex(data, "Subperiod")
    idxProjectID = FindHeaderIndex(data, "Project ID")
    idxProjectName = FindHeaderIndex(data, "Project Name")
    idxPersonName = FindHeaderIndex(data, "Name")
    idxHours = FindHeaderIndex(data, "Hours")
    idxAmount = FindHeaderIndex(data, "Amount")
    idxTotalExpense = FindHeaderIndex(data, "Total Expense")
    idxJournal = FindHeaderIndex(data, "Journal Cd")
    idxAccountL1 = FindHeaderIndex(data, "Level 1 Account Name")

    Dim dictYears As Object, dictPeriods As Object, dictPeople As Object
    Set dictYears = CreateObject("Scripting.Dictionary")
    Set dictPeriods = CreateObject("Scripting.Dictionary")
    Set dictPeople = CreateObject("Scripting.Dictionary")
    dictYears.CompareMode = vbTextCompare
    dictPeople.CompareMode = vbTextCompare

    Dim r As Long
    Dim fyText As String, account As String, personRaw As String
    Dim periodValue As Double
    Dim personCount As Long
    Dim defaultFY As String
    Dim defaultFYNum As Double

    defaultFY = ""
    defaultFYNum = -1E+99
    personCount = 0

    For r = 2 To UBound(data, 1)
        fyText = Trim$(CStr(data(r, idxFY)))
        If Len(fyText) > 0 Then
            If Not dictYears.Exists(fyText) Then dictYears.Add fyText, True
            If IsNumeric(fyText) Then
                If CDbl(fyText) > defaultFYNum Then
                    defaultFYNum = CDbl(fyText)
                    defaultFY = fyText
                End If
            ElseIf Len(defaultFY) = 0 Then
                defaultFY = fyText
            End If
        End If

        periodValue = ToNumber(data(r, idxPeriod))
        If periodValue <> 0 Or Len(Trim$(CStr(data(r, idxPeriod)))) > 0 Then
            If Not dictPeriods.Exists(CStr(periodValue)) Then dictPeriods.Add CStr(periodValue), periodValue
        End If

        account = Trim$(CStr(data(r, idxAccountL1)))
        personRaw = Trim$(CStr(data(r, idxPersonName)))
        If StrComp(account, "Direct Labor", vbTextCompare) = 0 And Len(personRaw) > 0 Then
            personCount = personCount + 1
            If Not dictPeople.Exists(personRaw) Then dictPeople.Add personRaw, True
        End If
    Next r

    If dictYears.Count = 0 Or dictPeriods.Count = 0 Then
        Err.Raise vbObjectError + 1002, , "Fiscal Year or Period values could not be found in GL with all data."
    End If
    If personCount = 0 Then
        Err.Raise vbObjectError + 1003, , "No Direct Labor rows with person names were found."
    End If

    Dim defaultPeriod As Double
    defaultPeriod = -1E+99
    For r = 2 To UBound(data, 1)
        If StrComp(Trim$(CStr(data(r, idxFY))), defaultFY, vbTextCompare) = 0 Then
            periodValue = ToNumber(data(r, idxPeriod))
            If periodValue > defaultPeriod Then defaultPeriod = periodValue
        End If
    Next r
    If defaultPeriod = -1E+99 Then defaultPeriod = 1

    Dim priorFY As String, priorPeriod As Double
    If defaultPeriod = 1 Then
        If IsNumeric(defaultFY) Then
            priorFY = CStr(CDbl(defaultFY) - 1)
        Else
            priorFY = defaultFY
        End If
        priorPeriod = 12
    Else
        priorFY = defaultFY
        priorPeriod = defaultPeriod - 1
    End If

    Dim priorExpense As Double, priorRevenue As Double
    Dim amountValue As Double, totalExpenseValue As Double
    priorExpense = 0
    priorRevenue = 0

    For r = 2 To UBound(data, 1)
        If StrComp(Trim$(CStr(data(r, idxFY))), priorFY, vbTextCompare) = 0 _
           And ToNumber(data(r, idxPeriod)) = priorPeriod Then

            account = Trim$(CStr(data(r, idxAccountL1)))
            amountValue = ToNumber(data(r, idxAmount))
            totalExpenseValue = ToNumber(data(r, idxTotalExpense))

            If IsCostCategory(account) Then priorExpense = priorExpense + totalExpenseValue
            If StrComp(account, "Revenue", vbTextCompare) = 0 Then priorRevenue = priorRevenue - amountValue
        End If
    Next r

    Dim defaultROS As Double
    defaultROS = 0.05
    If Abs(priorRevenue) > 0.005 Then defaultROS = (priorRevenue - priorExpense) / priorRevenue
    If defaultROS < -1 Or defaultROS > 0.75 Then defaultROS = 0.05

    ' Remove prior generated slicer caches before deleting source tables/sheets.
    SetStage "Cleanup", "Removing generated slicer caches and old dashboard sheets"
    DeleteGeneratedSlicerCaches wb

    If Not wsSource Is Nothing Then wsSource.Activate
    DeleteSheetIfExists wb, WEEKLY_DASHBOARD
    DeleteSheetIfExists wb, PERSON_DASHBOARD
    DeleteSheetIfExists wb, WEEKLY_MODEL_SHEET
    DeleteSheetIfExists wb, PERSON_MODEL_SHEET

    ' ------------------------------------------------------------------------
    ' Build weekly dashboard data
    ' ------------------------------------------------------------------------
    SetStage "Weekly model", "Creating weekly dashboard data"
    Set wsWeeklyModel = wb.Worksheets.Add(After:=wb.Worksheets(wb.Worksheets.Count))
    wsWeeklyModel.Name = WEEKLY_MODEL_SHEET

    Dim weeklyHeaders As Variant
    weeklyHeaders = Array( _
        "Fiscal Year", "Period", "Week", "Project Name", "Project ID", "Person Name", _
        "Account Category", "Journal Cd", "Direct Labor", "Subcontracts", "Materials", _
        "Other Direct Costs", "Unbillable", "Burden", "Total Expenses", "Hours", "Posted Revenue")

    Dim c As Long
    For c = 0 To UBound(weeklyHeaders)
        wsWeeklyModel.Cells(1, c + 1).Value = weeklyHeaders(c)
    Next c

    Dim glRows As Long
    glRows = UBound(data, 1) - 1

    Dim weeklyArr() As Variant
    ReDim weeklyArr(1 To glRows, 1 To 17)

    Dim personArr() As Variant
    ReDim personArr(1 To personCount, 1 To 10)

    Dim personWrite As Long
    personWrite = 0

    Dim fyOut As Variant, fyNum As Double
    Dim weekValue As Double
    Dim projectID As String, projectName As String, projectNameRaw As String
    Dim personName As String
    Dim journal As String
    Dim rawHours As Double, hoursValue As Double
    Dim directLabor As Double, subcontracts As Double, materials As Double
    Dim odc As Double, unbillable As Double, burden As Double, expense As Double
    Dim postedRevenue As Double
    Dim isCost As Boolean
    Dim outRow As Long

    For r = 2 To UBound(data, 1)
        outRow = r - 1

        fyText = Trim$(CStr(data(r, idxFY)))
        If IsNumeric(fyText) Then
            fyNum = CDbl(fyText)
            fyOut = fyNum
        Else
            fyOut = fyText
        End If

        periodValue = ToNumber(data(r, idxPeriod))
        weekValue = ToNumber(data(r, idxSubperiod))
        projectID = Trim$(CStr(data(r, idxProjectID)))
        If Len(projectID) = 0 Then projectID = "(No Project ID)"
        projectNameRaw = Trim$(CStr(data(r, idxProjectName)))
        If Len(projectNameRaw) = 0 Then projectName = "(No Project Name)" Else projectName = projectNameRaw
        personRaw = Trim$(CStr(data(r, idxPersonName)))
        If Len(personRaw) = 0 Then personName = "(Unassigned)" Else personName = personRaw
        account = Trim$(CStr(data(r, idxAccountL1)))
        journal = Trim$(CStr(data(r, idxJournal)))
        amountValue = ToNumber(data(r, idxAmount))
        totalExpenseValue = ToNumber(data(r, idxTotalExpense))
        rawHours = ToNumber(data(r, idxHours))

        isCost = IsCostCategory(account)
        If isCost And StrComp(journal, "REV", vbTextCompare) <> 0 Then hoursValue = rawHours Else hoursValue = 0

        If StrComp(account, "Direct Labor", vbTextCompare) = 0 Then directLabor = amountValue Else directLabor = 0
        If StrComp(account, "DIR Subcontracts", vbTextCompare) = 0 Then subcontracts = amountValue Else subcontracts = 0
        If StrComp(account, "DIR Materials", vbTextCompare) = 0 Then materials = amountValue Else materials = 0
        If StrComp(account, "Other Direct Costs", vbTextCompare) = 0 Then odc = amountValue Else odc = 0
        If StrComp(account, "DIR Unbillable", vbTextCompare) = 0 Then unbillable = amountValue Else unbillable = 0
        If isCost Then burden = totalExpenseValue - amountValue Else burden = 0
        If isCost Then expense = totalExpenseValue Else expense = 0
        If StrComp(account, "Revenue", vbTextCompare) = 0 Then postedRevenue = -amountValue Else postedRevenue = 0

        weeklyArr(outRow, 1) = fyOut
        weeklyArr(outRow, 2) = periodValue
        weeklyArr(outRow, 3) = weekValue
        weeklyArr(outRow, 4) = projectName
        weeklyArr(outRow, 5) = projectID
        weeklyArr(outRow, 6) = personName
        weeklyArr(outRow, 7) = account
        weeklyArr(outRow, 8) = journal
        weeklyArr(outRow, 9) = directLabor
        weeklyArr(outRow, 10) = subcontracts
        weeklyArr(outRow, 11) = materials
        weeklyArr(outRow, 12) = odc
        weeklyArr(outRow, 13) = unbillable
        weeklyArr(outRow, 14) = burden
        weeklyArr(outRow, 15) = expense
        weeklyArr(outRow, 16) = hoursValue
        weeklyArr(outRow, 17) = postedRevenue

        If StrComp(account, "Direct Labor", vbTextCompare) = 0 And Len(personRaw) > 0 Then
            personWrite = personWrite + 1
            personArr(personWrite, 1) = fyOut
            personArr(personWrite, 2) = periodValue
            personArr(personWrite, 3) = weekValue
            personArr(personWrite, 4) = projectName
            personArr(personWrite, 5) = projectID
            personArr(personWrite, 6) = personRaw
            personArr(personWrite, 7) = hoursValue
            personArr(personWrite, 8) = amountValue
            personArr(personWrite, 9) = totalExpenseValue - amountValue
            personArr(personWrite, 10) = totalExpenseValue
        End If
    Next r

    SetStage "Math audit", "Validating derived GL rows and accounting identities"
    AuditModelMath weeklyArr, glRows, personArr, personWrite

    wsWeeklyModel.Range("A2").Resize(glRows, 17).Value = weeklyArr
    Set loWeekly = wsWeeklyModel.ListObjects.Add(xlSrcRange, wsWeeklyModel.Range("A1").Resize(glRows + 1, 17), , xlYes)
    loWeekly.Name = WEEKLY_TABLE_NAME
    loWeekly.TableStyle = "TableStyleLight2"
    wsWeeklyModel.Columns("A:Q").AutoFit

    ' ------------------------------------------------------------------------
    ' Build person dashboard data
    ' ------------------------------------------------------------------------
    SetStage "Person model", "Creating person dashboard data"
    Set wsPersonModel = wb.Worksheets.Add(After:=wb.Worksheets(wb.Worksheets.Count))
    wsPersonModel.Name = PERSON_MODEL_SHEET

    Dim personHeaders As Variant
    personHeaders = Array("Fiscal Year", "Period", "Week", "Project Name", "Project ID", "Person Name", _
                          "Hours", "Direct Labor Cost", "Burden", "Loaded Cost")
    For c = 0 To UBound(personHeaders)
        wsPersonModel.Cells(1, c + 1).Value = personHeaders(c)
    Next c

    wsPersonModel.Range("A2").Resize(personCount, 10).Value = personArr
    Set loPerson = wsPersonModel.ListObjects.Add(xlSrcRange, wsPersonModel.Range("A1").Resize(personCount + 1, 10), , xlYes)
    loPerson.Name = PERSON_TABLE_NAME
    loPerson.TableStyle = "TableStyleLight2"
    wsPersonModel.Columns("A:J").AutoFit

    ' ------------------------------------------------------------------------
    ' Create dashboards
    ' ------------------------------------------------------------------------
    SetStage "Dashboard sheets", "Creating Weekly and Person dashboards"
    Set wsWeekly = wb.Worksheets.Add(After:=wb.Worksheets(wb.Worksheets.Count))
    wsWeekly.Name = WEEKLY_DASHBOARD
    Set wsPerson = wb.Worksheets.Add(After:=wb.Worksheets(wb.Worksheets.Count))
    wsPerson.Name = PERSON_DASHBOARD

    SetupDashboardCanvas wsWeekly, "A1:R51"
    SetupDashboardCanvas wsPerson, "A1:R55"

    ' ========================================================================
    ' WEEKLY GL DASHBOARD
    ' ========================================================================
    MergeSet wsWeekly, "A1:N2", "WEEKLY FINANCIAL DASHBOARD"
    StyleRange wsWeekly.Range("A1:N2"), mNavy, mWhite, 20, True, xlLeft
    MergeSet wsWeekly, "O1:R2", "ARCFIELD" & vbLf & "WEEKLY FINANCIALS"
    StyleRange wsWeekly.Range("O1:R2"), mNavy, mWhite, 9, True, xlCenter
    wsWeekly.Rows("1:2").RowHeight = 26

    MergeSet wsWeekly, "A3:R3", "FILTERS  |  Fiscal Year, Period, Project ID, and Person"
    StyleRange wsWeekly.Range("A3:R3"), mBlueLight, mNavy, 9, True, xlLeft
    wsWeekly.Rows("4:10").RowHeight = 18

    Dim scWFY As SlicerCache, scWPeriod As SlicerCache, scWProjectID As SlicerCache, scWPerson As SlicerCache
    SetStage "Weekly slicers", "Creating Fiscal Year slicer"
    Set scWFY = CreateTableSlicer(wb, loWeekly, "Fiscal Year", wsWeekly, "WGL_FY", "Fiscal Year", "A4:C10", 1)
    SetStage "Weekly slicers", "Creating Period slicer"
    Set scWPeriod = CreateTableSlicer(wb, loWeekly, "Period", wsWeekly, "WGL_Period", "Period", "D4:F10", 1)
    SetStage "Weekly slicers", "Creating Project ID slicer"
    Set scWProjectID = CreateTableSlicer(wb, loWeekly, "Project ID", wsWeekly, "WGL_ProjectID", "Project ID", "G4:L10", 1)
    SetStage "Weekly slicers", "Creating Person slicer"
    Set scWPerson = CreateTableSlicer(wb, loWeekly, "Person Name", wsWeekly, "WGL_Person", "Person", "M4:R10", 2)

    SetSlicerSingleSelection scWFY, defaultFY
    SetSlicerSingleSelection scWPeriod, Format$(defaultPeriod, "0")
    On Error Resume Next
    scWProjectID.ClearManualFilter
    scWPerson.ClearManualFilter
    On Error GoTo CleanFail

    ' Scenario controls.
    ' Worksheet Data Validation is intentionally avoided. This Excel build returned
    ' Error 1004 for both range-backed and inline validation lists. Forecast Method
    ' and Revenue Basis are therefore clickable dashboard buttons, which are more
    ' reliable in managed desktop Excel and look cleaner than cell dropdowns.
    SetStage "Weekly controls", "Creating Forecast Method, Revenue Basis, and Assumed ROS controls"
    wsWeekly.Range("A11:R13").Interior.Color = mWhite
    wsWeekly.Range("A11:R13").Font.Color = mText

    MergeSet wsWeekly, "A11:D11", "Forecast Method"
    MergeSet wsWeekly, "E11:H11", "Revenue Basis"
    MergeSet wsWeekly, "I11:R11", "Assumed ROS"
    StyleRange wsWeekly.Range("A11:D11"), mWhite, mMuted, 8.5, True, xlCenter
    StyleRange wsWeekly.Range("E11:H11"), mWhite, mMuted, 8.5, True, xlCenter
    StyleRange wsWeekly.Range("I11:R11"), mWhite, mMuted, 8.5, True, xlCenter

    wsWeekly.Rows(12).RowHeight = 28
    wsWeekly.Rows(13).RowHeight = 8

    ' A12 and E12 are the scenario state cells. The buttons cover these cells
    ' visually, while all dashboard formulas continue to reference them directly.
    wsWeekly.Range("A12").Value = "Actual Run Rate"
    wsWeekly.Range("E12").Value = "Cost + Assumed ROS"
    wsWeekly.Range("I12").Value = defaultROS
    StyleInputCell wsWeekly.Range("I12:R12")
    wsWeekly.Range("I12:R12").HorizontalAlignment = xlCenterAcrossSelection
    wsWeekly.Range("I12:R12").NumberFormat = "0.0%;[Red](0.0%);-"

    SetStage "Weekly controls", "Creating Forecast Method buttons"
    AddScenarioButton wsWeekly, "A12:B12", "WGL_Forecast_RunRate", "Actual Run Rate", "ArcfieldScenarioButtonClick"
    AddScenarioButton wsWeekly, "C12:D12", "WGL_Forecast_LastWeek", "Last Actual Week", "ArcfieldScenarioButtonClick"

    SetStage "Weekly controls", "Creating Revenue Basis buttons"
    AddScenarioButton wsWeekly, "E12:F12", "WGL_Revenue_CostROS", "Cost + Assumed ROS", "ArcfieldScenarioButtonClick"
    AddScenarioButton wsWeekly, "G12:H12", "WGL_Revenue_Posted", "Posted GL Revenue", "ArcfieldScenarioButtonClick"

    UpdateScenarioButtonStyles wsWeekly
    SetStage "Weekly controls", "Scenario controls created successfully"


    SetStage "Weekly calculations", "Building visible-row helper formulas and KPI calculations"
    Dim weeklyLastRow As Long
    weeklyLastRow = glRows + 1

    ' Hidden actual helper calculations X:AB.
    Dim weekHelperCols As Variant, helperModelCols As Variant
    weekHelperCols = Array("X", "Y", "Z", "AA", "AB")
    helperModelCols = Array("I", "J", "K", "L", "M", "N", "P", "O", "Q")

    Dim wk As Long, metric As Long
    For wk = 1 To 5
        For metric = 0 To UBound(helperModelCols)
            wsWeekly.Range(CStr(weekHelperCols(wk - 1)) & CStr(3 + metric)).Formula = _
                BuildVisibleConditionalSumFormula(WEEKLY_MODEL_SHEET, CStr(helperModelCols(metric)), 2, weeklyLastRow, "C", CStr(wk))
        Next metric
        wsWeekly.Range(CStr(weekHelperCols(wk - 1)) & "12").Formula = _
            "=IF(OR(ABS(" & CStr(weekHelperCols(wk - 1)) & "10)>0.005,ABS(" & CStr(weekHelperCols(wk - 1)) & "9)>0.005),""ACTUAL"",""FRCST"")"
    Next wk

    ' KPI cards.
    CreateFormulaKpiCard wsWeekly, "A15:C18", "ACTUAL EXPENSES", "=G29", "$#,##0;[Red]($#,##0);-", mBlue
    CreateFormulaKpiCard wsWeekly, "D15:F18", "ACTUAL REVENUE", "=G31", "$#,##0;[Red]($#,##0);-", mBlueMid
    CreateFormulaKpiCard wsWeekly, "G15:I18", "ACTUAL PROFIT", "=G30", "$#,##0;[Red]($#,##0);-", mCyan
    CreateFormulaKpiCard wsWeekly, "J15:L18", "EAC REVENUE", "=I31", "$#,##0;[Red]($#,##0);-", mBlue
    CreateFormulaKpiCard wsWeekly, "M15:O18", "EAC MARGIN ON SALES", "=I33", "0.0%;[Red](0.0%);-", mBlueMid
    CreateFormulaKpiCard wsWeekly, "P15:R18", "ACTUAL HOURS", "=G28", "#,##0;[Red](#,##0);-", mNavy

    ' Weekly rollup headers.
    wsWeekly.Range("A20").Value = "ROLLUP"
    For wk = 1 To 5
        wsWeekly.Cells(20, 1 + wk).Value = "Week " & wk
    Next wk
    wsWeekly.Range("G20").Value = "ACTUAL TO DATE"
    wsWeekly.Range("H20").Value = "FORECAST REMAINING"
    wsWeekly.Range("I20").Value = "EAC / TOTAL"
    StyleRange wsWeekly.Range("A20:I20"), mNavy, mWhite, 8.5, True, xlCenter
    wsWeekly.Range("A20").HorizontalAlignment = xlLeft

    wsWeekly.Range("A21").Value = "STATUS"
    For wk = 1 To 5
        wsWeekly.Cells(21, 1 + wk).Formula = "=" & CStr(weekHelperCols(wk - 1)) & "12"
    Next wk
    StyleRange wsWeekly.Range("A21:I21"), mBlueLight, mNavy, 8, True, xlCenter
    wsWeekly.Range("A21").HorizontalAlignment = xlLeft

    Dim metricNames As Variant
    metricNames = Array("Direct Labor", "DIR Subcontracts", "DIR Materials", "Other Direct Costs", _
                        "DIR Unbillable", "Burdens", "Hours", "Total Expenses", "Profit", _
                        "Revenue through FCCM", "Margin % on Cost", "Margin % Sales")
    For metric = 0 To UBound(metricNames)
        wsWeekly.Range("A" & CStr(22 + metric)).Value = metricNames(metric)
    Next metric

    Dim rawHelperRows As Variant, visibleRows As Variant
    rawHelperRows = Array(3, 4, 5, 6, 7, 8, 9)
    visibleRows = Array(22, 23, 24, 25, 26, 27, 28)

    Dim visibleCol As String, helperCol As String
    Dim helperRow As Long, visibleRow As Long
    Dim runRate As String, lastActual As String

    For metric = 0 To UBound(rawHelperRows)
        For wk = 1 To 5
            visibleCol = ColumnLetter(1 + wk)
            helperCol = CStr(weekHelperCols(wk - 1))
            helperRow = CLng(rawHelperRows(metric))
            visibleRow = CLng(visibleRows(metric))
            runRate = "IFERROR(SUMIF($X$12:$AB$12,""ACTUAL"",$X" & helperRow & ":$AB" & helperRow & ")/COUNTIF($X$12:$AB$12,""ACTUAL""),0)"
            lastActual = "IFERROR(LOOKUP(2,1/($X$12:$AB$12=""ACTUAL""),$X" & helperRow & ":$AB" & helperRow & "),0)"
            wsWeekly.Range(visibleCol & visibleRow).Formula = _
                "=IF(" & helperCol & "$12=""ACTUAL""," & helperCol & helperRow & ",IF($A$12=""Last Actual Week""," & lastActual & "," & runRate & "))"
        Next wk
    Next metric

    For wk = 1 To 5
        visibleCol = ColumnLetter(1 + wk)
        helperCol = CStr(weekHelperCols(wk - 1))
        wsWeekly.Range(visibleCol & "29").Formula = "=SUM(" & visibleCol & "22:" & visibleCol & "27)"
        wsWeekly.Range(visibleCol & "31").Formula = _
            "=IF(AND(" & helperCol & "$12=""ACTUAL"",$E$12=""Posted GL Revenue"",ABS(" & helperCol & "11)>0.005)," & _
            helperCol & "11,IFERROR(" & visibleCol & "29/(1-$I$12)," & visibleCol & "29))"
        wsWeekly.Range(visibleCol & "30").Formula = "=" & visibleCol & "31-" & visibleCol & "29"
        wsWeekly.Range(visibleCol & "32").Formula = "=IFERROR(" & visibleCol & "30/" & visibleCol & "29,0)"
        wsWeekly.Range(visibleCol & "33").Formula = "=IFERROR(" & visibleCol & "30/" & visibleCol & "31,0)"
    Next wk

    Dim rr As Long
    For rr = 22 To 31
        wsWeekly.Range("G" & rr).Formula = "=SUMIF($B$21:$F$21,""ACTUAL"",B" & rr & ":F" & rr & ")"
        wsWeekly.Range("H" & rr).Formula = "=SUMIF($B$21:$F$21,""FRCST"",B" & rr & ":F" & rr & ")"
        wsWeekly.Range("I" & rr).Formula = "=SUM(B" & rr & ":F" & rr & ")"
    Next rr
    wsWeekly.Range("G32").Formula = "=IFERROR(G30/G29,0)"
    wsWeekly.Range("H32").Formula = "=IFERROR(H30/H29,0)"
    wsWeekly.Range("I32").Formula = "=IFERROR(I30/I29,0)"
    wsWeekly.Range("G33").Formula = "=IFERROR(G30/G31,0)"
    wsWeekly.Range("H33").Formula = "=IFERROR(H30/H31,0)"
    wsWeekly.Range("I33").Formula = "=IFERROR(I30/I31,0)"

    For rr = 22 To 33
        If rr Mod 2 = 0 Then
            StyleRange wsWeekly.Range("A" & rr & ":I" & rr), mWhite, mText, 9.5, False, xlRight
        Else
            StyleRange wsWeekly.Range("A" & rr & ":I" & rr), mBluePale, mText, 9.5, False, xlRight
        End If
        wsWeekly.Range("A" & rr).HorizontalAlignment = xlLeft
    Next rr
    wsWeekly.Range("A29:I33").Font.Bold = True
    wsWeekly.Range("B22:I27").NumberFormat = "$#,##0;[Red]($#,##0);-"
    wsWeekly.Range("B28:I28").NumberFormat = "#,##0;[Red](#,##0);-"
    wsWeekly.Range("B29:I31").NumberFormat = "$#,##0;[Red]($#,##0);-"
    wsWeekly.Range("B32:I33").NumberFormat = "0.0%;[Red](0.0%);-"

    ' Period Outlook.
    MergeSet wsWeekly, "K20:R21", "PERIOD OUTLOOK"
    StyleRange wsWeekly.Range("K20:R21"), mNavy, mWhite, 11, True, xlCenter
    MergeSet wsWeekly, "K22:M22", "METRIC"
    MergeSet wsWeekly, "N22:O22", "ACTUAL"
    MergeSet wsWeekly, "P22:Q22", "FORECAST"
    wsWeekly.Range("R22").Value = "EAC"
    StyleRange wsWeekly.Range("K22:R22"), mBlueLight, mNavy, 8.5, True, xlCenter

    Dim outlookLabels As Variant
    outlookLabels = Array( _
        Array("Direct Labor", 22), Array("Subcontracts", 23), Array("Burdens", 27), _
        Array("Hours", 28), Array("Total Expenses", 29), Array("Profit", 30), _
        Array("Revenue through FCCM", 31), Array("Margin % ROC", 32), Array("Margin % ROS", 33))

    For metric = 0 To UBound(outlookLabels)
        rr = 23 + metric
        visibleRow = CLng(outlookLabels(metric)(1))
        MergeSet wsWeekly, "K" & rr & ":M" & rr, CStr(outlookLabels(metric)(0))
        MergeFormula wsWeekly, "N" & rr & ":O" & rr, "=G" & visibleRow
        MergeFormula wsWeekly, "P" & rr & ":Q" & rr, "=H" & visibleRow
        wsWeekly.Range("R" & rr).Formula = "=I" & visibleRow
        If metric Mod 2 = 0 Then
            wsWeekly.Range("K" & rr & ":R" & rr).Interior.Color = mWhite
        Else
            wsWeekly.Range("K" & rr & ":R" & rr).Interior.Color = mBluePale
        End If
        wsWeekly.Range("K" & rr & ":M" & rr).Font.Color = mMuted
        wsWeekly.Range("N" & rr & ":R" & rr).Font.Bold = True
    Next metric
    wsWeekly.Range("N23:R25").NumberFormat = "$#,##0;[Red]($#,##0);-"
    wsWeekly.Range("N26:R26").NumberFormat = "#,##0;[Red](#,##0);-"
    wsWeekly.Range("N27:R29").NumberFormat = "$#,##0;[Red]($#,##0);-"
    wsWeekly.Range("N30:R31").NumberFormat = "0.0%;[Red](0.0%);-"

    ' Weekly chart helpers.
    wsWeekly.Range("X20").Value = "Metric"
    For wk = 1 To 5
        wsWeekly.Cells(20, 24 + wk).Value = "Week " & wk
    Next wk

    Dim costChartRows As Variant
    costChartRows = Array(Array("Direct Labor", 22), Array("Subcontracts", 23), Array("Materials", 24), _
                          Array("ODCs", 25), Array("Unbillable", 26), Array("Burdens", 27))
    For metric = 0 To UBound(costChartRows)
        rr = 21 + metric
        wsWeekly.Range("X" & rr).Value = CStr(costChartRows(metric)(0))
        visibleRow = CLng(costChartRows(metric)(1))
        For wk = 1 To 5
            wsWeekly.Cells(rr, 24 + wk).Formula = "=" & ColumnLetter(1 + wk) & visibleRow
        Next wk
    Next metric

    wsWeekly.Range("X29").Value = "Metric"
    wsWeekly.Range("X30").Value = "Revenue"
    wsWeekly.Range("X31").Value = "Profit"
    wsWeekly.Range("X33").Value = "Metric"
    wsWeekly.Range("X34").Value = "Margin on Sales"
    wsWeekly.Range("X36").Value = "Metric"
    wsWeekly.Range("X37").Value = "Hours"

    For wk = 1 To 5
        c = 24 + wk
        visibleCol = ColumnLetter(1 + wk)
        wsWeekly.Cells(29, c).Value = "Week " & wk
        wsWeekly.Cells(30, c).Formula = "=" & visibleCol & "31"
        wsWeekly.Cells(31, c).Formula = "=" & visibleCol & "30"
        wsWeekly.Cells(33, c).Value = "Week " & wk
        wsWeekly.Cells(34, c).Formula = "=" & visibleCol & "33"
        wsWeekly.Cells(36, c).Value = "Week " & wk
        wsWeekly.Cells(37, c).Formula = "=" & visibleCol & "28"
    Next wk

    Dim co As ChartObject
    Dim ser As Series

    ' Force formulas to resolve before charts inspect their source ranges. The
    ' workbook is still in manual calculation mode at this point.
    SetStage "Weekly charts", "Calculating weekly chart helper ranges"
    Application.CalculateFull

    SetStage "Weekly charts", "Creating Weekly Cost Mix chart"
    Set co = AddChartAtRange(wsWeekly, "A36:I50", wsWeekly.Range("X20:AC26"), xlColumnStacked, xlRows, "WGL_WeeklyCostMix")
    ClearChartSeries co.Chart
    For rr = 21 To 26
        Set ser = co.Chart.SeriesCollection.NewSeries
        ser.Name = CStr(wsWeekly.Range("X" & rr).Value)
        ser.XValues = wsWeekly.Range("Y20:AC20")
        ser.Values = wsWeekly.Range("Y" & rr & ":AC" & rr)
        ser.ChartType = xlColumnStacked
    Next rr
    StyleChartBase co.Chart, "Weekly Cost Mix"
    With co.Chart
        .PlotVisibleOnly = False
        .HasLegend = True
        .Legend.Position = xlLegendPositionBottom
        ApplySeriesFillColors co.Chart, Array(mNavy, mBlue, mBlueMid, mCyan, HexColor("#77C8D8"), mSlate)
    End With
    DoEvents
    SetStage "Weekly charts", "Formatting Weekly Cost Mix axes"
    SafeFormatValueAxis co.Chart, "WGL_WeeklyCostMix", xlPrimary, "$0.0,""K"";[Red]($0.0,""K"");-"
    SafeFormatCategoryAxis co.Chart, "WGL_WeeklyCostMix", False

    SetStage "Weekly charts", "Creating Revenue and Profit chart"
    Set co = AddChartAtRange(wsWeekly, "J36:R50", wsWeekly.Range("X29:AC31"), xlColumnClustered, xlRows, "WGL_RevenueProfit")
    ClearChartSeries co.Chart

    Set ser = co.Chart.SeriesCollection.NewSeries
    ser.Name = "Revenue"
    ser.XValues = wsWeekly.Range("Y29:AC29")
    ser.Values = wsWeekly.Range("Y30:AC30")
    ser.ChartType = xlColumnClustered
    ser.AxisGroup = xlPrimary

    Set ser = co.Chart.SeriesCollection.NewSeries
    ser.Name = "Profit"
    ser.XValues = wsWeekly.Range("Y29:AC29")
    ser.Values = wsWeekly.Range("Y31:AC31")
    ser.ChartType = xlLine
    ser.AxisGroup = xlSecondary

    StyleChartBase co.Chart, "Weekly Revenue and Profit"
    With co.Chart
        .PlotVisibleOnly = False
        .HasLegend = True
        .Legend.Position = xlLegendPositionBottom
        If .SeriesCollection.Count >= 2 Then
            .SeriesCollection(1).Format.Fill.ForeColor.RGB = mBlue
            .SeriesCollection(2).Format.Line.ForeColor.RGB = mNavy
            .SeriesCollection(2).Format.Line.Weight = 2.25
        End If
    End With
    DoEvents
    SetStage "Weekly charts", "Formatting Revenue and Profit axes"
    SafeFormatValueAxis co.Chart, "WGL_RevenueProfit", xlPrimary, "$0.0,""K"";[Red]($0.0,""K"");-"
    SafeFormatValueAxis co.Chart, "WGL_RevenueProfit", xlSecondary, "$0.0,""K"";[Red]($0.0,""K"");-"
    SafeFormatCategoryAxis co.Chart, "WGL_RevenueProfit", False


    ' ========================================================================
    ' PERSON GL DASHBOARD
    ' ========================================================================
    MergeSet wsPerson, "A1:N2", "PERSON ANALYTICS DASHBOARD"
    StyleRange wsPerson.Range("A1:N2"), mNavy, mWhite, 20, True, xlLeft
    MergeSet wsPerson, "O1:R2", "ARCFIELD" & vbLf & "PERSON ANALYTICS"
    StyleRange wsPerson.Range("O1:R2"), mNavy, mWhite, 9, True, xlCenter
    wsPerson.Rows("1:2").RowHeight = 26

    MergeSet wsPerson, "A3:R3", "FILTERS  |  Fiscal Year, Period, Week, Project ID, and Person"
    StyleRange wsPerson.Range("A3:R3"), mBlueLight, mNavy, 9, True, xlLeft
    wsPerson.Rows("4:10").RowHeight = 18

    Dim scPFY As SlicerCache, scPPeriod As SlicerCache, scPWeek As SlicerCache
    Dim scPProjectID As SlicerCache, scPPerson As SlicerCache
    SetStage "Person slicers", "Creating Fiscal Year slicer"
    Set scPFY = CreateTableSlicer(wb, loPerson, "Fiscal Year", wsPerson, "PGL_FY", "Fiscal Year", "A4:B10", 1)
    SetStage "Person slicers", "Creating Period slicer"
    Set scPPeriod = CreateTableSlicer(wb, loPerson, "Period", wsPerson, "PGL_Period", "Period", "C4:D10", 1)
    SetStage "Person slicers", "Creating Week slicer"
    Set scPWeek = CreateTableSlicer(wb, loPerson, "Week", wsPerson, "PGL_Week", "Week", "E4:F10", 1)
    SetStage "Person slicers", "Creating Project ID slicer"
    Set scPProjectID = CreateTableSlicer(wb, loPerson, "Project ID", wsPerson, "PGL_ProjectID", "Project ID", "G4:L10", 1)
    SetStage "Person slicers", "Creating Person Name slicer"
    Set scPPerson = CreateTableSlicer(wb, loPerson, "Person Name", wsPerson, "PGL_Person", "Person Name", "M4:R10", 2)

    SetSlicerSingleSelection scPFY, defaultFY
    SetSlicerSingleSelection scPPeriod, Format$(defaultPeriod, "0")
    On Error Resume Next
    scPWeek.ClearManualFilter
    scPProjectID.ClearManualFilter
    scPPerson.ClearManualFilter
    On Error GoTo CleanFail

    Dim personLastRow As Long
    personLastRow = personCount + 1

    ' Hidden summary X:AD.
    WriteHorizontalArray wsPerson.Range("X1"), Array("Person Name", "Hours", "Direct Labor Cost", "Burden", "Loaded Cost", "Loaded Cost / Hr", "Rank")

    Dim peopleKeys As Variant
    peopleKeys = dictPeople.Keys
    Dim peopleUniqueCount As Long
    peopleUniqueCount = dictPeople.Count

    For r = 0 To peopleUniqueCount - 1
        rr = r + 2
        wsPerson.Range("X" & rr).Value = CStr(peopleKeys(r))
        wsPerson.Range("Y" & rr).Formula = BuildVisiblePersonSumFormula(PERSON_MODEL_SHEET, "G", 2, personLastRow, "F", "$X" & rr)
        wsPerson.Range("Z" & rr).Formula = BuildVisiblePersonSumFormula(PERSON_MODEL_SHEET, "H", 2, personLastRow, "F", "$X" & rr)
        wsPerson.Range("AA" & rr).Formula = BuildVisiblePersonSumFormula(PERSON_MODEL_SHEET, "I", 2, personLastRow, "F", "$X" & rr)
        wsPerson.Range("AB" & rr).Formula = BuildVisiblePersonSumFormula(PERSON_MODEL_SHEET, "J", 2, personLastRow, "F", "$X" & rr)
        wsPerson.Range("AC" & rr).Formula = "=IFERROR(AB" & rr & "/Y" & rr & ",0)"
        wsPerson.Range("AD" & rr).Formula = _
            "=IF((ABS(Y" & rr & ")+ABS(AB" & rr & "))=0,"""",RANK.EQ(AB" & rr & ",$AB$2:$AB$" & (peopleUniqueCount + 1) & ",0)+COUNTIF($AB$2:AB" & rr & ",AB" & rr & ")-1)"
    Next r

    Dim personSummaryEnd As Long
    personSummaryEnd = peopleUniqueCount + 1

    CreateFormulaKpiCard wsPerson, "A13:C17", "ACTIVE PEOPLE", _
        "=COUNT($AD$2:$AD$" & personSummaryEnd & ")", "0", mNavy
    CreateFormulaKpiCard wsPerson, "D13:F17", "DIRECT LABOR HOURS", _
        BuildVisibleSumFormula(PERSON_MODEL_SHEET, "G", 2, personLastRow), "#,##0;[Red](#,##0);-", mBlue
    CreateFormulaKpiCard wsPerson, "G13:I17", "DIRECT LABOR COST", _
        BuildVisibleSumFormula(PERSON_MODEL_SHEET, "H", 2, personLastRow), "$#,##0;[Red]($#,##0);-", mBlueMid
    CreateFormulaKpiCard wsPerson, "J13:L17", "BURDEN", _
        BuildVisibleSumFormula(PERSON_MODEL_SHEET, "I", 2, personLastRow), "$#,##0;[Red]($#,##0);-", mCyan
    CreateFormulaKpiCard wsPerson, "M13:O17", "LOADED COST", _
        BuildVisibleSumFormula(PERSON_MODEL_SHEET, "J", 2, personLastRow), "$#,##0;[Red]($#,##0);-", mBlue
    CreateFormulaKpiCard wsPerson, "P13:R17", "LOADED COST / HR", "=IFERROR(M14/D14,0)", _
        "$#,##0.00;[Red]($#,##0.00);-", mNavy

    MergeSet wsPerson, "A19:F19", "TOP PEOPLE"
    StyleRange wsPerson.Range("A19:F19"), mNavy, mWhite, 10, True, xlLeft
    WriteHorizontalArray wsPerson.Range("A20"), Array("Person Name", "Hours", "Direct Labor Cost", "Burden", "Loaded Cost", "Loaded Cost / Hr")
    StyleRange wsPerson.Range("A20:F20"), mBlueLight, mNavy, 8.5, True, xlCenter

    ' Top 15 using classic formulas, so this does not require FILTER/SORT/TAKE.
    Dim topRow As Long, rankNum As Long
    For topRow = 21 To 35
        rankNum = topRow - 20
        wsPerson.Range("A" & topRow).Formula = _
            "=IFERROR(INDEX($X$2:$X$" & personSummaryEnd & ",MATCH(" & rankNum & ",$AD$2:$AD$" & personSummaryEnd & ",0)),"""")"
        wsPerson.Range("B" & topRow).Formula = _
            "=IFERROR(INDEX($Y$2:$Y$" & personSummaryEnd & ",MATCH(" & rankNum & ",$AD$2:$AD$" & personSummaryEnd & ",0)),"""")"
        wsPerson.Range("C" & topRow).Formula = _
            "=IFERROR(INDEX($Z$2:$Z$" & personSummaryEnd & ",MATCH(" & rankNum & ",$AD$2:$AD$" & personSummaryEnd & ",0)),"""")"
        wsPerson.Range("D" & topRow).Formula = _
            "=IFERROR(INDEX($AA$2:$AA$" & personSummaryEnd & ",MATCH(" & rankNum & ",$AD$2:$AD$" & personSummaryEnd & ",0)),"""")"
        wsPerson.Range("E" & topRow).Formula = _
            "=IFERROR(INDEX($AB$2:$AB$" & personSummaryEnd & ",MATCH(" & rankNum & ",$AD$2:$AD$" & personSummaryEnd & ",0)),"""")"
        wsPerson.Range("F" & topRow).Formula = _
            "=IFERROR(INDEX($AC$2:$AC$" & personSummaryEnd & ",MATCH(" & rankNum & ",$AD$2:$AD$" & personSummaryEnd & ",0)),"""")"
    Next topRow

    ' Keep the ranking table compact and readable. The canvas default uses WrapText,
    ' which caused names to spill into the next row in earlier builds.
    wsPerson.Range("A21:F35").Interior.Color = mWhite
    wsPerson.Range("A21:F35").Font.Size = 9
    wsPerson.Range("A21:F35").WrapText = False
    wsPerson.Range("A21:F35").VerticalAlignment = xlCenter
    wsPerson.Range("A21:A35").HorizontalAlignment = xlLeft
    wsPerson.Range("A21:A35").ShrinkToFit = True
    wsPerson.Range("B21:F35").HorizontalAlignment = xlRight
    wsPerson.Range("B21:B35").NumberFormat = "#,##0;[Red](#,##0);-"
    wsPerson.Range("C21:E35").NumberFormat = "$#,##0;[Red]($#,##0);-"
    wsPerson.Range("F21:F35").NumberFormat = "$#,##0.00;[Red]($#,##0.00);-"
    wsPerson.Rows("21:35").RowHeight = 21

    ' Give the ranking table enough width without making the entire dashboard wide.
    wsPerson.Columns("A").ColumnWidth = 20
    wsPerson.Columns("B").ColumnWidth = 9
    wsPerson.Columns("C").ColumnWidth = 14
    wsPerson.Columns("D").ColumnWidth = 11
    wsPerson.Columns("E").ColumnWidth = 13
    wsPerson.Columns("F").ColumnWidth = 12

    MergeSet wsPerson, "G19:R19", "PERSON CHARTS"
    StyleRange wsPerson.Range("G19:R19"), mNavy, mWhite, 10, True, xlLeft

    ' Person chart helper ranges.
    WriteHorizontalArray wsPerson.Range("AE1"), Array("Person Name", "Direct Labor Cost", "Burden")
    WriteHorizontalArray wsPerson.Range("AI1"), Array("Metric", "Week 1", "Week 2", "Week 3", "Week 4", "Week 5")
    wsPerson.Range("AI2").Value = "Hours"
    wsPerson.Range("AI3").Value = "Loaded Cost"

    For r = 0 To 14
        rr = 2 + r
        topRow = 21 + r
        wsPerson.Range("AE" & rr).Formula = "=A" & topRow
        wsPerson.Range("AF" & rr).Formula = "=C" & topRow
        wsPerson.Range("AG" & rr).Formula = "=D" & topRow
    Next r

    For wk = 1 To 5
        c = 35 + wk
        wsPerson.Cells(2, c).Formula = BuildVisibleConditionalSumFormula(PERSON_MODEL_SHEET, "G", 2, personLastRow, "C", CStr(wk))
        wsPerson.Cells(3, c).Formula = BuildVisibleConditionalSumFormula(PERSON_MODEL_SHEET, "J", 2, personLastRow, "C", CStr(wk))
    Next wk

    ' Calculate the ranking table and helper ranges before creating charts.
    ' Without this, Excel can cache only the first resolved formula result while
    ' Application.Calculation is still manual.
    SetStage "Person charts", "Calculating person chart source ranges"
    Application.CalculateFull

    SetStage "Person charts", "Creating Hours by Person chart"
    Set co = AddChartAtRange(wsPerson, "G20:L35", wsPerson.Range("A20:B35"), xlBarClustered, xlColumns, "PGL_HoursByPerson")
    ClearChartSeries co.Chart
    Set ser = co.Chart.SeriesCollection.NewSeries
    ser.Name = "Hours"
    ser.XValues = wsPerson.Range("A21:A35")
    ser.Values = wsPerson.Range("B21:B35")
    ser.ChartType = xlBarClustered
    StyleChartBase co.Chart, "Hours by Person"
    With co.Chart
        .PlotVisibleOnly = False
        .HasLegend = False
        ApplySeriesFillColors co.Chart, Array(mBlue)
    End With
    DoEvents
    SetStage "Person charts", "Formatting Hours by Person axes"
    SafeFormatValueAxis co.Chart, "PGL_HoursByPerson", xlPrimary, "#,##0"
    SafeFormatCategoryAxis co.Chart, "PGL_HoursByPerson", True

    SetStage "Person charts", "Creating Cost and Burden by Person chart"
    Set co = AddChartAtRange(wsPerson, "M20:R35", wsPerson.Range("AE1:AG16"), xlBarStacked, xlColumns, "PGL_CostByPerson")
    ClearChartSeries co.Chart

    Set ser = co.Chart.SeriesCollection.NewSeries
    ser.Name = "Direct Labor Cost"
    ser.XValues = wsPerson.Range("AE2:AE16")
    ser.Values = wsPerson.Range("AF2:AF16")
    ser.ChartType = xlBarStacked

    Set ser = co.Chart.SeriesCollection.NewSeries
    ser.Name = "Burden"
    ser.XValues = wsPerson.Range("AE2:AE16")
    ser.Values = wsPerson.Range("AG2:AG16")
    ser.ChartType = xlBarStacked

    StyleChartBase co.Chart, "Direct Labor Cost and Burden by Person"
    With co.Chart
        .PlotVisibleOnly = False
        .HasLegend = True
        .Legend.Position = xlLegendPositionBottom
        ApplySeriesFillColors co.Chart, Array(mBlue, mCyan)
    End With
    DoEvents
    SetStage "Person charts", "Formatting Cost and Burden axes"
    SafeFormatValueAxis co.Chart, "PGL_CostByPerson", xlPrimary, "$0.0,""K"";[Red]($0.0,""K"");-"
    SafeFormatCategoryAxis co.Chart, "PGL_CostByPerson", True

    SetStage "Person charts", "Creating Weekly Hours and Loaded Cost chart"
    Set co = AddChartAtRange(wsPerson, "A38:R54", wsPerson.Range("AI1:AN3"), xlColumnClustered, xlRows, "PGL_WeeklyHoursCost")
    ClearChartSeries co.Chart

    Set ser = co.Chart.SeriesCollection.NewSeries
    ser.Name = "Hours"
    ser.XValues = wsPerson.Range("AJ1:AN1")
    ser.Values = wsPerson.Range("AJ2:AN2")
    ser.ChartType = xlLine
    ser.AxisGroup = xlSecondary

    Set ser = co.Chart.SeriesCollection.NewSeries
    ser.Name = "Loaded Cost"
    ser.XValues = wsPerson.Range("AJ1:AN1")
    ser.Values = wsPerson.Range("AJ3:AN3")
    ser.ChartType = xlColumnClustered
    ser.AxisGroup = xlPrimary

    StyleChartBase co.Chart, "Weekly Hours and Loaded Cost for Current Selection"
    With co.Chart
        .PlotVisibleOnly = False
        .HasLegend = True
        .Legend.Position = xlLegendPositionBottom
        If .SeriesCollection.Count >= 2 Then
            .SeriesCollection(1).Format.Line.ForeColor.RGB = mCyan
            .SeriesCollection(1).Format.Line.Weight = 2.5
            .SeriesCollection(2).Format.Fill.ForeColor.RGB = mBlue
        End If
    End With
    DoEvents
    SetStage "Person charts", "Formatting Weekly Hours and Loaded Cost axes"
    SafeFormatCategoryAxis co.Chart, "PGL_WeeklyHoursCost", False
    SafeFormatValueAxis co.Chart, "PGL_WeeklyHoursCost", xlPrimary, "$0.0,""K"";[Red]($0.0,""K"");-"
    SafeFormatValueAxis co.Chart, "PGL_WeeklyHoursCost", xlSecondary, "#,##0"


    ' Hide helper areas and model sheets.
    wsWeekly.Columns("X:AX").Hidden = True
    wsPerson.Columns("X:AN").Hidden = True
    SetStage "Finalize", "Hiding helper sheets and recalculating workbook"
    wsWeeklyModel.Visible = xlSheetVeryHidden
    wsPersonModel.Visible = xlSheetVeryHidden

    Application.Calculation = xlCalculationAutomatic
    Application.CalculateFullRebuild
    DoEvents

    SetStage "Math audit", "Validating calculated dashboard totals, profit, and margins"
    AuditCalculatedDashboard wsWeekly, wsPerson

    SetStage "Finalize", "Refreshing dashboard charts after helper columns were hidden"
    RefreshDashboardCharts wsWeekly
    RefreshDashboardCharts wsPerson

    SetStage "Finalize", "Validating dashboard chart structures"
    ValidateChartStructure wsWeekly, "WGL_WeeklyCostMix", 6
    ValidateChartStructure wsWeekly, "WGL_RevenueProfit", 2
    ValidateChartStructure wsPerson, "PGL_HoursByPerson", 1
    ValidateChartStructure wsPerson, "PGL_CostByPerson", 2
    ValidateChartStructure wsPerson, "PGL_WeeklyHoursCost", 2

    SetStage "Complete", "Dashboard build completed successfully"
    buildSucceeded = True
    wsWeekly.Activate

CleanExit:
    Application.StatusBar = oldStatus
    Application.DisplayAlerts = oldAlerts
    Application.EnableEvents = oldEvents
    Application.ScreenUpdating = oldScreen
    Application.Calculation = oldCalc

    If buildSucceeded Then
        MsgBox "Arcfield dashboards are complete." & vbCrLf & vbCrLf & _
               "Created:" & vbCrLf & _
               "  - " & WEEKLY_DASHBOARD & vbCrLf & _
               "  - " & PERSON_DASHBOARD & vbCrLf & vbCrLf & _
               "All dashboard charts and formulas have been recalculated.", _
               vbInformation, "Arcfield Dashboards"
    End If
    Exit Sub

CleanFail:
    Dim msg As String
    Dim failNum As Long
    Dim failDesc As String
    Dim failSource As String

    ' Capture Err BEFORE writing to the debug log. On Error Resume Next inside
    ' the logger can reset the global Err object, which can cause the popup to
    ' misleadingly display Error 0 even though the log had the real error.
    failNum = Err.Number
    failDesc = Err.Description
    failSource = Err.Source

    LogFailure failNum, failDesc, failSource
    msg = "Arcfield dashboard build failed." & vbCrLf & vbCrLf & _
          "Stage: " & mStage & vbCrLf & _
          "Error " & failNum & ": " & failDesc & vbCrLf & _
          "Source: " & failSource & vbCrLf & vbCrLf & _
          "A detailed trace was written to the '" & DEBUG_SHEET & "' sheet." & vbCrLf & _
          "Send me the Stage, Error, and last 5 rows of that log."
    On Error Resume Next
    If Not mDebugSheet Is Nothing Then mDebugSheet.Visible = xlSheetVisible
    Application.StatusBar = oldStatus
    Application.DisplayAlerts = oldAlerts
    Application.EnableEvents = oldEvents
    Application.ScreenUpdating = oldScreen
    Application.Calculation = oldCalc
    On Error GoTo 0
    MsgBox msg, vbCritical, "Arcfield Dashboards"
End Sub

' ============================================================================
' Workbook / data helpers
' ============================================================================

Private Sub InitColors()
    mNavy = HexColor("#003E52")
    mBlue = HexColor("#006F8E")
    mBlueMid = HexColor("#1788A8")
    mCyan = HexColor("#2BA8C4")
    mBlueLight = HexColor("#DCEFF4")
    mBluePale = HexColor("#F3F9FB")
    mWhite = HexColor("#FFFFFF")
    mText = HexColor("#18333D")
    mMuted = HexColor("#667B84")
    mBorder = HexColor("#D5E3E8")
    mRed = HexColor("#C84A4A")
    mSlate = HexColor("#6E7F86")
    mInputBlue = RGB(0, 0, 255)
End Sub

Private Function GetWorksheetIfExists(ByVal wb As Workbook, ByVal sheetName As String) As Worksheet
    On Error Resume Next
    Set GetWorksheetIfExists = wb.Worksheets(sheetName)
    On Error GoTo 0
End Function

Private Sub DeleteSheetIfExists(ByVal wb As Workbook, ByVal sheetName As String)
    Dim ws As Worksheet
    Set ws = GetWorksheetIfExists(wb, sheetName)
    If Not ws Is Nothing Then ws.Delete
End Sub

Private Function LastUsedRow(ByVal ws As Worksheet) As Long
    Dim f As Range
    Set f = ws.Cells.Find(What:="*", After:=ws.Cells(1, 1), LookIn:=xlFormulas, _
                          LookAt:=xlPart, SearchOrder:=xlByRows, SearchDirection:=xlPrevious, MatchCase:=False)
    If f Is Nothing Then LastUsedRow = 0 Else LastUsedRow = f.Row
End Function

Private Function LastUsedColumn(ByVal ws As Worksheet) As Long
    Dim f As Range
    Set f = ws.Cells.Find(What:="*", After:=ws.Cells(1, 1), LookIn:=xlFormulas, _
                          LookAt:=xlPart, SearchOrder:=xlByColumns, SearchDirection:=xlPrevious, MatchCase:=False)
    If f Is Nothing Then LastUsedColumn = 0 Else LastUsedColumn = f.Column
End Function

Private Function FindHeaderIndex(ByVal data As Variant, ByVal requiredHeader As String) As Long
    Dim c As Long
    For c = 1 To UBound(data, 2)
        If StrComp(NormalizeText(CStr(data(1, c))), NormalizeText(requiredHeader), vbTextCompare) = 0 Then
            FindHeaderIndex = c
            Exit Function
        End If
    Next c
    Err.Raise vbObjectError + 1100, , "Required column '" & requiredHeader & "' was not found in GL with all data."
End Function

Private Function NormalizeText(ByVal value As String) As String
    Dim s As String
    s = LCase$(Trim$(value))
    Do While InStr(s, "  ") > 0
        s = Replace$(s, "  ", " ")
    Loop
    NormalizeText = s
End Function

Private Function ToNumber(ByVal v As Variant) As Double
    On Error GoTo NotNumber
    If IsError(v) Or IsEmpty(v) Or IsNull(v) Then
        ToNumber = 0
    ElseIf IsNumeric(v) Then
        ToNumber = CDbl(v)
    Else
        Dim s As String, neg As Boolean
        s = Trim$(CStr(v))
        neg = (Left$(s, 1) = "(" And Right$(s, 1) = ")")
        s = Replace$(s, "$", "")
        s = Replace$(s, ",", "")
        s = Replace$(s, "%", "")
        s = Replace$(s, "(", "")
        s = Replace$(s, ")", "")
        If IsNumeric(s) Then
            ToNumber = CDbl(s)
            If neg Then ToNumber = -ToNumber
        Else
            ToNumber = 0
        End If
    End If
    Exit Function
NotNumber:
    ToNumber = 0
End Function

Private Function IsCostCategory(ByVal account As String) As Boolean
    IsCostCategory = _
        (StrComp(account, "Direct Labor", vbTextCompare) = 0) Or _
        (StrComp(account, "DIR Subcontracts", vbTextCompare) = 0) Or _
        (StrComp(account, "DIR Materials", vbTextCompare) = 0) Or _
        (StrComp(account, "Other Direct Costs", vbTextCompare) = 0) Or _
        (StrComp(account, "DIR Unbillable", vbTextCompare) = 0)
End Function

Private Sub DeleteGeneratedSlicerCaches(ByVal wb As Workbook)
    Dim i As Long, j As Long
    Dim sc As SlicerCache
    Dim shouldDelete As Boolean

    On Error Resume Next
    For i = wb.SlicerCaches.Count To 1 Step -1
        Set sc = wb.SlicerCaches(i)
        shouldDelete = False
        For j = 1 To sc.Slicers.Count
            If Left$(sc.Slicers(j).Name, 4) = "WGL_" Or Left$(sc.Slicers(j).Name, 4) = "PGL_" Then
                shouldDelete = True
                Exit For
            End If
        Next j
        If Left$(sc.Name, 4) = "WGL_" Or Left$(sc.Name, 4) = "PGL_" Then shouldDelete = True
        If shouldDelete Then sc.Delete
    Next i
    On Error GoTo 0
End Sub

Private Sub AuditModelMath( _
    ByRef weeklyArr() As Variant, _
    ByVal weeklyRows As Long, _
    ByRef personArr() As Variant, _
    ByVal personRows As Long)

    Dim r As Long
    Dim componentTotal As Double
    Dim expenseValue As Double
    Dim personLoaded As Double

    For r = 1 To weeklyRows
        componentTotal = ToNumber(weeklyArr(r, 9)) + ToNumber(weeklyArr(r, 10)) + _
                         ToNumber(weeklyArr(r, 11)) + ToNumber(weeklyArr(r, 12)) + _
                         ToNumber(weeklyArr(r, 13)) + ToNumber(weeklyArr(r, 14))
        expenseValue = ToNumber(weeklyArr(r, 15))
        If Abs(componentTotal - expenseValue) > 0.01 Then
            Err.Raise vbObjectError + 1300, "AuditModelMath", _
                "Weekly model accounting identity failed on derived row " & r & _
                ". Components=" & Format$(componentTotal, "0.00") & _
                ", Total Expense=" & Format$(expenseValue, "0.00")
        End If
    Next r

    For r = 1 To personRows
        personLoaded = ToNumber(personArr(r, 8)) + ToNumber(personArr(r, 9))
        If Abs(personLoaded - ToNumber(personArr(r, 10))) > 0.01 Then
            Err.Raise vbObjectError + 1301, "AuditModelMath", _
                "Person model loaded-cost identity failed on derived row " & r
        End If
    Next r

    LogTrace "Math audit passed | weekly rows=" & weeklyRows & _
             " | direct labor person rows=" & personRows
End Sub

Private Sub AuditCalculatedDashboard(ByVal wsWeekly As Worksheet, ByVal wsPerson As Worksheet)
    Dim c As Long
    Dim expenseValue As Double
    Dim componentTotal As Double
    Dim profitValue As Double
    Dim revenueValue As Double
    Dim expectedValue As Double

    For c = 2 To 9
        componentTotal = Application.WorksheetFunction.Sum(wsWeekly.Range(wsWeekly.Cells(22, c), wsWeekly.Cells(27, c)))
        expenseValue = ToNumber(wsWeekly.Cells(29, c).Value2)
        If Abs(componentTotal - expenseValue) > 0.02 Then
            Err.Raise vbObjectError + 1310, "AuditCalculatedDashboard", _
                "Weekly dashboard Total Expenses does not equal cost components in column " & ColumnLetter(c)
        End If

        profitValue = ToNumber(wsWeekly.Cells(30, c).Value2)
        revenueValue = ToNumber(wsWeekly.Cells(31, c).Value2)
        If Abs(profitValue - (revenueValue - expenseValue)) > 0.02 Then
            Err.Raise vbObjectError + 1311, "AuditCalculatedDashboard", _
                "Weekly dashboard Profit does not equal Revenue minus Expenses in column " & ColumnLetter(c)
        End If

        If Abs(expenseValue) > 0.000001 Then
            expectedValue = profitValue / expenseValue
        Else
            expectedValue = 0
        End If
        If Abs(ToNumber(wsWeekly.Cells(32, c).Value2) - expectedValue) > 0.0001 Then
            Err.Raise vbObjectError + 1312, "AuditCalculatedDashboard", _
                "Margin on Cost validation failed in column " & ColumnLetter(c)
        End If

        If Abs(revenueValue) > 0.000001 Then
            expectedValue = profitValue / revenueValue
        Else
            expectedValue = 0
        End If
        If Abs(ToNumber(wsWeekly.Cells(33, c).Value2) - expectedValue) > 0.0001 Then
            Err.Raise vbObjectError + 1313, "AuditCalculatedDashboard", _
                "Margin on Sales validation failed in column " & ColumnLetter(c)
        End If
    Next c

    If Abs(ToNumber(wsPerson.Range("M14").Value2) - _
           (ToNumber(wsPerson.Range("G14").Value2) + ToNumber(wsPerson.Range("J14").Value2))) > 0.02 Then
        Err.Raise vbObjectError + 1314, "AuditCalculatedDashboard", _
            "Person dashboard Loaded Cost does not equal Direct Labor Cost plus Burden."
    End If

    If Abs(ToNumber(wsPerson.Range("D14").Value2)) > 0.000001 Then
        expectedValue = ToNumber(wsPerson.Range("M14").Value2) / ToNumber(wsPerson.Range("D14").Value2)
    Else
        expectedValue = 0
    End If
    If Abs(ToNumber(wsPerson.Range("P14").Value2) - expectedValue) > 0.01 Then
        Err.Raise vbObjectError + 1315, "AuditCalculatedDashboard", _
            "Person dashboard Loaded Cost per Hour validation failed."
    End If

    LogTrace "Calculated dashboard math audit passed"
End Sub

' ============================================================================
' Slicer helpers
' ============================================================================

Private Function CreateTableSlicer( _
    ByVal wb As Workbook, _
    ByVal sourceTable As ListObject, _
    ByVal sourceField As String, _
    ByVal destinationSheet As Worksheet, _
    ByVal slicerName As String, _
    ByVal caption As String, _
    ByVal targetAddress As String, _
    Optional ByVal numberOfColumns As Long = 1) As SlicerCache

    Dim sc As SlicerCache
    Dim sl As Slicer
    Dim target As Range
    Dim lc As ListColumn
    Dim cacheName As String
    Dim errNum As Long
    Dim errDesc As String
    Dim attemptDetails As String
    Dim sourceSheet As Worksheet
    Dim sourceVisibility As XlSheetVisibility
    Dim addErr As Long
    Dim addDesc As String
    Dim topPos As Double, leftPos As Double, slicerWidth As Double, slicerHeight As Double

    On Error GoTo SlicerFail

    Set target = destinationSheet.Range(targetAddress)
    Set sourceSheet = sourceTable.Parent
    sourceVisibility = sourceSheet.Visible

    ' Validate the field before touching the slicer COM API.
    On Error Resume Next
    Set lc = sourceTable.ListColumns(sourceField)
    On Error GoTo SlicerFail
    If lc Is Nothing Then
        Err.Raise vbObjectError + 1200, "CreateTableSlicer", _
                  "Table field '" & sourceField & "' was not found in " & sourceTable.Name & "."
    End If

    cacheName = slicerName & "_Cache"
    DeleteSlicerCacheByName wb, cacheName

    topPos = CDbl(target.Top + 2)
    leftPos = CDbl(target.Left + 2)
    slicerWidth = CDbl(Application.Max(80, target.Width - 4))
    slicerHeight = CDbl(Application.Max(60, target.Height - 4))

    ' Table slicer creation is unusually sensitive to Excel build / COM call style.
    ' Retain the positional-argument slicer compatibility path. Some desktop
    ' Excel builds return Error 5 even though the same call works with positional args.
    If sourceSheet.Visible <> xlSheetVisible Then sourceSheet.Visible = xlSheetVisible
    sourceSheet.Activate

    Set sc = Nothing
    attemptDetails = ""

    ' Attempt 1: simplest positional Add2 call. This mirrors the syntax produced by
    ' working table-slicer examples and lets Excel generate the cache name.
    LogTrace "Slicer Add2 attempt 1 | table=" & sourceTable.Name & " | field=" & sourceField & " | positional, auto cache name"
    On Error Resume Next
    Err.Clear
    Set sc = wb.SlicerCaches.Add2(sourceTable, sourceField)
    addErr = Err.Number
    addDesc = Err.Description
    Err.Clear
    On Error GoTo SlicerFail
    If sc Is Nothing Then
        attemptDetails = attemptDetails & "Attempt 1: " & addErr & " " & addDesc & "; "
    End If

    ' Attempt 2: positional call with an explicit unique cache name and xlSlicer.
    If sc Is Nothing Then
        LogTrace "Slicer Add2 attempt 2 | positional + explicit cache name + xlSlicer"
        On Error Resume Next
        Err.Clear
        Set sc = wb.SlicerCaches.Add2(sourceTable, sourceField, cacheName, xlSlicer)
        addErr = Err.Number
        addDesc = Err.Description
        Err.Clear
        On Error GoTo SlicerFail
        If sc Is Nothing Then
            attemptDetails = attemptDetails & "Attempt 2: " & addErr & " " & addDesc & "; "
        End If
    End If

    ' Attempt 3: use the validated ListColumn name explicitly. Usually identical to
    ' sourceField, but this avoids hidden whitespace / header normalization surprises.
    If sc Is Nothing Then
        LogTrace "Slicer Add2 attempt 3 | validated ListColumn.Name=" & lc.Name
        On Error Resume Next
        Err.Clear
        Set sc = wb.SlicerCaches.Add2(sourceTable, CStr(lc.Name), cacheName, xlSlicer)
        addErr = Err.Number
        addDesc = Err.Description
        Err.Clear
        On Error GoTo SlicerFail
        If sc Is Nothing Then
            attemptDetails = attemptDetails & "Attempt 3: " & addErr & " " & addDesc & "; "
        End If
    End If

    ' Older Excel builds can behave differently with Add vs Add2. Use this only as a
    ' final compatibility fallback.
    If sc Is Nothing Then
        LogTrace "Slicer Add fallback | positional SlicerCaches.Add"
        On Error Resume Next
        Err.Clear
        Set sc = wb.SlicerCaches.Add(sourceTable, sourceField, cacheName)
        addErr = Err.Number
        addDesc = Err.Description
        Err.Clear
        On Error GoTo SlicerFail
        If sc Is Nothing Then
            attemptDetails = attemptDetails & "Add fallback: " & addErr & " " & addDesc & "; "
        End If
    End If

    If sc Is Nothing Then
        Err.Raise vbObjectError + 1201, "CreateTableSlicer", _
                  "Excel could not create a table slicer cache for '" & sourceField & _
                  "'. Attempts: " & attemptDetails
    End If

    LogTrace "Slicer cache created | actual cache name=" & sc.Name

    ' Place the visual slicer. Use positional arguments first because Slicers.Add has
    ' the same COM quirk on some Excel installations.
    destinationSheet.Activate
    Set sl = Nothing

    LogTrace "Slicers.Add attempt 1 | destination Worksheet object | slicer=" & slicerName
    On Error Resume Next
    Err.Clear
    Set sl = sc.Slicers.Add(destinationSheet, , slicerName, caption, _
                            topPos, leftPos, slicerWidth, slicerHeight)
    addErr = Err.Number
    addDesc = Err.Description
    Err.Clear
    On Error GoTo SlicerFail

    If sl Is Nothing Then
        attemptDetails = attemptDetails & "Slicers.Add worksheet: " & addErr & " " & addDesc & "; "
        LogTrace "Slicers.Add attempt 2 | destination sheet name string"
        On Error Resume Next
        Err.Clear
        Set sl = sc.Slicers.Add(destinationSheet.Name, , slicerName, caption, _
                                topPos, leftPos, slicerWidth, slicerHeight)
        addErr = Err.Number
        addDesc = Err.Description
        Err.Clear
        On Error GoTo SlicerFail
    End If

    If sl Is Nothing Then
        attemptDetails = attemptDetails & "Slicers.Add sheet name: " & addErr & " " & addDesc & "; "
        Err.Raise vbObjectError + 1202, "CreateTableSlicer", _
                  "The slicer cache was created, but Excel could not place slicer '" & _
                  caption & "'. Attempts: " & attemptDetails
    End If

    On Error Resume Next
    sl.Style = "SlicerStyleLight2"
    If numberOfColumns < 1 Then numberOfColumns = 1
    sl.NumberOfColumns = numberOfColumns
    sc.SortItems = xlSlicerSortAscending
    On Error GoTo SlicerFail

    ' Restore source-sheet visibility only if it had been hidden before this call.
    If sourceVisibility <> xlSheetVisible Then sourceSheet.Visible = sourceVisibility

    Set CreateTableSlicer = sc
    Exit Function

SlicerFail:
    errNum = Err.Number
    errDesc = Err.Description
    On Error Resume Next
    If Not sourceSheet Is Nothing Then
        If sourceVisibility <> xlSheetVisible Then sourceSheet.Visible = sourceVisibility
    End If
    If Not sc Is Nothing Then sc.Delete
    On Error GoTo 0
    Err.Raise vbObjectError + 1203, "CreateTableSlicer", _
              "Could not create slicer '" & caption & "' from field '" & sourceField & _
              "' on table '" & sourceTable.Name & "'. Excel error " & errNum & ": " & errDesc
End Function

Private Sub DeleteSlicerCacheByName(ByVal wb As Workbook, ByVal cacheName As String)
    Dim sc As SlicerCache
    On Error Resume Next
    Set sc = wb.SlicerCaches(cacheName)
    If Not sc Is Nothing Then sc.Delete
    On Error GoTo 0
End Sub

Private Sub SetSlicerSingleSelection(ByVal sc As SlicerCache, ByVal desiredDisplayName As String)
    Dim si As SlicerItem
    Dim found As Boolean

    On Error Resume Next
    sc.ClearManualFilter
    found = False

    ' Select the requested item first, then clear the other items.
    For Each si In sc.SlicerItems
        If StrComp(CStr(si.Name), desiredDisplayName, vbTextCompare) = 0 Or _
           StrComp(CStr(si.Caption), desiredDisplayName, vbTextCompare) = 0 Then
            si.Selected = True
            found = True
            Exit For
        End If
    Next si

    If found Then
        For Each si In sc.SlicerItems
            If StrComp(CStr(si.Name), desiredDisplayName, vbTextCompare) <> 0 And _
               StrComp(CStr(si.Caption), desiredDisplayName, vbTextCompare) <> 0 Then
                si.Selected = False
            End If
        Next si
    End If
    On Error GoTo 0
End Sub

' ============================================================================
' Formula builders used with filtered helper tables
' ============================================================================

Private Function BuildVisibleConditionalSumFormula( _
    ByVal sheetName As String, _
    ByVal valueCol As String, _
    ByVal firstDataRow As Long, _
    ByVal lastDataRow As Long, _
    ByVal criterionCol As String, _
    ByVal criterionValue As String) As String

    Dim sh As String
    Dim valueFirst As String, valueRange As String, criterionRange As String

    sh = EscapeSheetName(sheetName)
    valueFirst = "'" & sh & "'!$" & valueCol & "$" & firstDataRow
    valueRange = "'" & sh & "'!$" & valueCol & "$" & firstDataRow & ":$" & valueCol & "$" & lastDataRow
    criterionRange = "'" & sh & "'!$" & criterionCol & "$" & firstDataRow & ":$" & criterionCol & "$" & lastDataRow

    BuildVisibleConditionalSumFormula = _
        "=SUMPRODUCT(SUBTOTAL(109,OFFSET(" & valueFirst & ",ROW(" & valueRange & ")-ROW(" & valueFirst & "),0,1)),--(" & criterionRange & "=" & criterionValue & "))"
End Function

Private Function BuildVisibleSumFormula( _
    ByVal sheetName As String, _
    ByVal valueCol As String, _
    ByVal firstDataRow As Long, _
    ByVal lastDataRow As Long) As String

    Dim sh As String
    Dim valueFirst As String, valueRange As String

    sh = EscapeSheetName(sheetName)
    valueFirst = "'" & sh & "'!$" & valueCol & "$" & firstDataRow
    valueRange = "'" & sh & "'!$" & valueCol & "$" & firstDataRow & ":$" & valueCol & "$" & lastDataRow

    BuildVisibleSumFormula = _
        "=SUMPRODUCT(SUBTOTAL(109,OFFSET(" & valueFirst & ",ROW(" & valueRange & ")-ROW(" & valueFirst & "),0,1)))"
End Function

Private Function BuildVisiblePersonSumFormula( _
    ByVal sheetName As String, _
    ByVal valueCol As String, _
    ByVal firstDataRow As Long, _
    ByVal lastDataRow As Long, _
    ByVal personCol As String, _
    ByVal personCellRef As String) As String

    Dim sh As String
    Dim valueFirst As String, valueRange As String, personRange As String

    sh = EscapeSheetName(sheetName)
    valueFirst = "'" & sh & "'!$" & valueCol & "$" & firstDataRow
    valueRange = "'" & sh & "'!$" & valueCol & "$" & firstDataRow & ":$" & valueCol & "$" & lastDataRow
    personRange = "'" & sh & "'!$" & personCol & "$" & firstDataRow & ":$" & personCol & "$" & lastDataRow

    BuildVisiblePersonSumFormula = _
        "=SUMPRODUCT(SUBTOTAL(109,OFFSET(" & valueFirst & ",ROW(" & valueRange & ")-ROW(" & valueFirst & "),0,1)),--(" & personRange & "=" & personCellRef & "))"
End Function

Private Function EscapeSheetName(ByVal sheetName As String) As String
    EscapeSheetName = Replace$(sheetName, "'", "''")
End Function

' ============================================================================
' Dashboard layout / formatting helpers
' ============================================================================

Private Sub SetupDashboardCanvas(ByVal ws As Worksheet, ByVal address As String)
    ActiveWindow.DisplayGridlines = False
    With ws.Range(address)
        .Interior.Color = mBluePale
        .Font.Name = "Aptos"
        .Font.Color = mText
        .VerticalAlignment = xlCenter
        .WrapText = True
    End With
    ws.Columns("A:R").ColumnWidth = 8.4
End Sub

Private Sub CreateFormulaKpiCard( _
    ByVal ws As Worksheet, _
    ByVal address As String, _
    ByVal title As String, _
    ByVal formula As String, _
    ByVal numberFormat As String, _
    ByVal accentColor As Long)

    Dim fullRange As Range, titleRange As Range, valueRange As Range
    Dim startRow As Long, endRow As Long, startCol As Long, endCol As Long

    Set fullRange = ws.Range(address)
    startRow = fullRange.Row
    endRow = fullRange.Row + fullRange.Rows.Count - 1
    startCol = fullRange.Column
    endCol = fullRange.Column + fullRange.Columns.Count - 1

    Set titleRange = ws.Range(ws.Cells(startRow, startCol), ws.Cells(startRow, endCol))
    Set valueRange = ws.Range(ws.Cells(startRow + 1, startCol), ws.Cells(endRow, endCol))

    fullRange.Interior.Color = mWhite
    titleRange.Merge
    titleRange.Cells(1, 1).Value = title
    valueRange.Merge
    valueRange.Cells(1, 1).Formula = formula

    With titleRange
        .Font.Color = accentColor
        .Font.Bold = True
        .Font.Size = 8.5
        .HorizontalAlignment = xlCenter
        .VerticalAlignment = xlCenter
    End With

    With valueRange
        .NumberFormat = numberFormat
        .Font.Color = mText
        .Font.Bold = True
        .Font.Size = 17
        .HorizontalAlignment = xlCenter
        .VerticalAlignment = xlCenter
    End With
End Sub

Private Sub StyleInputCell(ByVal target As Range)
    With target
        .Interior.Color = mWhite
        .Font.Bold = True
        .Font.Color = mInputBlue
        .HorizontalAlignment = xlCenter
        .VerticalAlignment = xlCenter
    End With
End Sub

Private Sub StyleRange( _
    ByVal target As Range, _
    ByVal fillColor As Long, _
    ByVal fontColor As Long, _
    ByVal fontSize As Double, _
    ByVal isBold As Boolean, _
    ByVal horizontalAlignment As XlHAlign)

    With target
        .Interior.Color = fillColor
        .Font.Color = fontColor
        .Font.Size = fontSize
        .Font.Bold = isBold
        .HorizontalAlignment = horizontalAlignment
        .VerticalAlignment = xlCenter
    End With
End Sub

Private Sub MergeSet(ByVal ws As Worksheet, ByVal address As String, ByVal value As Variant)
    With ws.Range(address)
        .Merge
        .Cells(1, 1).Value = value
    End With
End Sub

Private Sub MergeFormula(ByVal ws As Worksheet, ByVal address As String, ByVal formula As String)
    With ws.Range(address)
        .Merge
        .Cells(1, 1).Formula = formula
    End With
End Sub

Private Sub AddScenarioButton( _
    ByVal ws As Worksheet, _
    ByVal targetAddress As String, _
    ByVal shapeName As String, _
    ByVal caption As String, _
    ByVal actionMacro As String)

    Dim target As Range
    Dim shp As Shape
    Dim leftPos As Double, topPos As Double
    Dim buttonWidth As Double, buttonHeight As Double
    Dim localErr As Long, localDesc As String

    On Error GoTo ButtonFail
    Set target = ws.Range(targetAddress)

    On Error Resume Next
    ws.Shapes(shapeName).Delete
    On Error GoTo ButtonFail

    leftPos = target.Left + 2
    topPos = target.Top + 2
    buttonWidth = Application.Max(54, target.Width - 4)
    buttonHeight = Application.Max(18, target.Height - 4)

    LogTrace "Creating scenario button | name=" & shapeName & " | target=" & targetAddress

    Set shp = ws.Shapes.AddShape(msoShapeRoundedRectangle, _
                                 CSng(leftPos), CSng(topPos), _
                                 CSng(buttonWidth), CSng(buttonHeight))

    ' Keep the essential properties outside the cosmetic-formatting block.
    ' This prevents a harmless shape-formatting quirk from aborting the build.
    shp.Name = shapeName
    shp.Placement = xlMoveAndSize
    shp.OnAction = actionMacro

    On Error Resume Next
    shp.AlternativeText = caption
    shp.Line.Visible = msoTrue
    shp.Line.ForeColor.RGB = mBorder
    shp.Line.Weight = 0.75
    shp.Fill.Visible = msoTrue
    shp.Fill.Solid
    shp.Fill.ForeColor.RGB = mBlueLight
    shp.TextFrame2.TextRange.Text = caption
    shp.TextFrame2.TextRange.ParagraphFormat.Alignment = msoAlignCenter
    shp.TextFrame2.VerticalAnchor = msoAnchorMiddle
    shp.TextFrame2.MarginLeft = 2
    shp.TextFrame2.MarginRight = 2
    shp.TextFrame2.MarginTop = 1
    shp.TextFrame2.MarginBottom = 1
    shp.TextFrame2.TextRange.Font.Name = "Aptos"
    shp.TextFrame2.TextRange.Font.Size = 8.5
    shp.TextFrame2.TextRange.Font.Bold = msoTrue
    shp.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = mNavy
    ' Legacy TextFrame fallback for older desktop Excel builds.
    shp.TextFrame.Characters.Text = caption
    shp.TextFrame.HorizontalAlignment = xlHAlignCenter
    shp.TextFrame.VerticalAlignment = xlVAlignCenter
    On Error GoTo ButtonFail

    Exit Sub

ButtonFail:
    localErr = Err.Number
    localDesc = Err.Description
    On Error Resume Next
    If Not shp Is Nothing Then shp.Delete
    On Error GoTo 0
    Err.Raise vbObjectError + 1250, "AddScenarioButton", _
              "Could not create scenario button '" & caption & "' at " & targetAddress & _
              ". Excel error " & localErr & ": " & localDesc
End Sub

Private Sub SetScenarioButtonSelected(ByVal ws As Worksheet, ByVal shapeName As String, ByVal selected As Boolean)
    Dim shp As Shape

    On Error Resume Next
    Set shp = ws.Shapes(shapeName)
    On Error GoTo 0
    If shp Is Nothing Then Exit Sub

    On Error Resume Next
    If selected Then
        shp.Fill.ForeColor.RGB = mNavy
        shp.Line.ForeColor.RGB = mNavy
        shp.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = mWhite
    Else
        shp.Fill.ForeColor.RGB = mBlueLight
        shp.Line.ForeColor.RGB = mBorder
        shp.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = mNavy
    End If
    On Error GoTo 0
End Sub

Private Sub UpdateScenarioButtonStyles(ByVal ws As Worksheet)
    Dim forecastMode As String
    Dim revenueMode As String

    forecastMode = Trim$(CStr(ws.Range("A12").Value2))
    revenueMode = Trim$(CStr(ws.Range("E12").Value2))

    SetScenarioButtonSelected ws, "WGL_Forecast_RunRate", StrComp(forecastMode, "Actual Run Rate", vbTextCompare) = 0
    SetScenarioButtonSelected ws, "WGL_Forecast_LastWeek", StrComp(forecastMode, "Last Actual Week", vbTextCompare) = 0
    SetScenarioButtonSelected ws, "WGL_Revenue_CostROS", StrComp(revenueMode, "Cost + Assumed ROS", vbTextCompare) = 0
    SetScenarioButtonSelected ws, "WGL_Revenue_Posted", StrComp(revenueMode, "Posted GL Revenue", vbTextCompare) = 0
End Sub

Public Sub ArcfieldScenarioButtonClick()
    Dim ws As Worksheet
    Dim callerName As String
    Dim oldScreen As Boolean
    Dim errNum As Long, errDesc As String

    On Error GoTo ScenarioFail
    oldScreen = Application.ScreenUpdating
    Application.ScreenUpdating = False
    InitColors

    Set ws = GetWorksheetIfExists(ThisWorkbook, WEEKLY_DASHBOARD)
    If ws Is Nothing Then
        Err.Raise vbObjectError + 1251, "ArcfieldScenarioButtonClick", _
                  "The '" & WEEKLY_DASHBOARD & "' sheet does not exist. Rebuild the dashboards first."
    End If

    callerName = CStr(Application.Caller)

    Select Case callerName
        Case "WGL_Forecast_RunRate"
            ws.Range("A12").Value = "Actual Run Rate"
        Case "WGL_Forecast_LastWeek"
            ws.Range("A12").Value = "Last Actual Week"
        Case "WGL_Revenue_CostROS"
            ws.Range("E12").Value = "Cost + Assumed ROS"
        Case "WGL_Revenue_Posted"
            ws.Range("E12").Value = "Posted GL Revenue"
        Case Else
            Err.Raise vbObjectError + 1252, "ArcfieldScenarioButtonClick", _
                      "Unknown scenario button: " & callerName
    End Select

    UpdateScenarioButtonStyles ws
    Application.CalculateFull
    Application.ScreenUpdating = oldScreen
    Exit Sub

ScenarioFail:
    errNum = Err.Number
    errDesc = Err.Description
    Application.ScreenUpdating = oldScreen
    MsgBox "Could not update the Arcfield scenario control." & vbCrLf & vbCrLf & _
           "Error " & errNum & ": " & errDesc, vbExclamation, "Arcfield Dashboards"
End Sub


Private Sub WriteHorizontalArray(ByVal startCell As Range, ByVal values As Variant)
    Dim i As Long
    For i = LBound(values) To UBound(values)
        startCell.Offset(0, i - LBound(values)).Value = values(i)
    Next i
End Sub

' ============================================================================
' Chart helpers
' ============================================================================

Private Function AddChartAtRange( _
    ByVal ws As Worksheet, _
    ByVal targetAddress As String, _
    ByVal sourceRange As Range, _
    ByVal chartType As XlChartType, _
    ByVal plotBy As XlRowCol, _
    ByVal chartName As String) As ChartObject

    Dim target As Range
    Dim co As ChartObject
    Dim errNum As Long
    Dim errDesc As String

    On Error GoTo ChartFail
    Set target = ws.Range(targetAddress)

    Set co = ws.ChartObjects.Add( _
        Left:=CDbl(target.Left), _
        Top:=CDbl(target.Top), _
        Width:=CDbl(target.Width), _
        Height:=CDbl(target.Height))

    co.Name = chartName
    With co.Chart
        .ChartType = chartType
        .SetSourceData Source:=sourceRange, PlotBy:=plotBy
    End With

    Set AddChartAtRange = co
    Exit Function

ChartFail:
    errNum = Err.Number
    errDesc = Err.Description
    On Error Resume Next
    If Not co Is Nothing Then co.Delete
    On Error GoTo 0
    Err.Raise vbObjectError + 1301, "AddChartAtRange", _
              "Could not create chart '" & chartName & "' from " & sourceRange.Address(False, False, xlA1, True) & _
              ". Excel error " & errNum & ": " & errDesc
End Function

Private Sub ClearChartSeries(ByVal ch As Chart)
    Dim i As Long
    On Error Resume Next
    For i = ch.SeriesCollection.Count To 1 Step -1
        ch.SeriesCollection(i).Delete
    Next i
    On Error GoTo 0
End Sub

Private Sub SafeFormatCategoryAxis( _
    ByVal ch As Chart, _
    ByVal chartName As String, _
    Optional ByVal reversePlotOrder As Boolean = False)

    Dim ax As Axis
    Dim errNum As Long
    Dim errDesc As String

    On Error Resume Next
    Err.Clear

    ' Explicitly request a primary category axis. Some Excel builds do not
    ' materialize combo-chart axes until after the series have been configured.
    ch.HasAxis(xlCategory, xlPrimary) = True
    Set ax = Nothing
    Set ax = ch.Axes(xlCategory, xlPrimary)

    errNum = Err.Number
    errDesc = Err.Description
    Err.Clear

    If ax Is Nothing Or errNum <> 0 Then
        LogTrace "Axis formatting skipped | chart=" & chartName & _
                 " | axis=Category Primary | Excel error " & errNum & ": " & errDesc
        On Error GoTo 0
        Exit Sub
    End If

    ax.TickLabelPosition = xlTickLabelPositionLow
    ax.TickLabels.Orientation = 0
    If reversePlotOrder Then ax.ReversePlotOrder = True

    If Err.Number <> 0 Then
        LogTrace "Axis formatting partially skipped | chart=" & chartName & _
                 " | axis=Category Primary | Excel error " & Err.Number & ": " & Err.Description
        Err.Clear
    Else
        LogTrace "Axis formatted | chart=" & chartName & " | axis=Category Primary"
    End If

    On Error GoTo 0
End Sub

Private Sub SafeFormatValueAxis( _
    ByVal ch As Chart, _
    ByVal chartName As String, _
    ByVal axisGroup As XlAxisGroup, _
    ByVal numberFormat As String)

    Dim ax As Axis
    Dim errNum As Long
    Dim errDesc As String
    Dim axisLabel As String

    If axisGroup = xlSecondary Then
        axisLabel = "Value Secondary"
    Else
        axisLabel = "Value Primary"
    End If

    On Error Resume Next
    Err.Clear

    ' Explicitly create the requested value axis before accessing Axes().
    ' This prevents Method 'Axes' of object '_Chart' failed on combo charts.
    ch.HasAxis(xlValue, axisGroup) = True
    DoEvents
    Set ax = Nothing
    Set ax = ch.Axes(xlValue, axisGroup)

    errNum = Err.Number
    errDesc = Err.Description
    Err.Clear

    If ax Is Nothing Or errNum <> 0 Then
        LogTrace "Axis formatting skipped | chart=" & chartName & _
                 " | axis=" & axisLabel & " | Excel error " & errNum & ": " & errDesc
        On Error GoTo 0
        Exit Sub
    End If

    If Len(numberFormat) > 0 Then ax.TickLabels.NumberFormat = numberFormat

    If Err.Number <> 0 Then
        LogTrace "Axis formatting partially skipped | chart=" & chartName & _
                 " | axis=" & axisLabel & " | Excel error " & Err.Number & ": " & Err.Description
        Err.Clear
    Else
        LogTrace "Axis formatted | chart=" & chartName & " | axis=" & axisLabel
    End If

    On Error GoTo 0
End Sub

Private Sub RefreshDashboardCharts(ByVal ws As Worksheet)
    Dim co As ChartObject
    On Error Resume Next
    For Each co In ws.ChartObjects
        co.Chart.PlotVisibleOnly = False
        co.Chart.Refresh
    Next co
    On Error GoTo 0
End Sub

Private Sub ValidateChartStructure(ByVal ws As Worksheet, ByVal chartName As String, ByVal expectedSeries As Long)
    Dim co As ChartObject
    Dim actualSeries As Long

    On Error GoTo ValidationFail
    Set co = ws.ChartObjects(chartName)
    actualSeries = co.Chart.SeriesCollection.Count

    If actualSeries < expectedSeries Then
        Err.Raise vbObjectError + 1302, "ValidateChartStructure", _
                  "Chart '" & chartName & "' has " & actualSeries & _
                  " series; expected at least " & expectedSeries & "."
    End If

    LogTrace "Chart verified | " & ws.Name & " | " & chartName & _
             " | series=" & actualSeries & " | PlotVisibleOnly=" & CStr(co.Chart.PlotVisibleOnly)
    Exit Sub

ValidationFail:
    Err.Raise Err.Number, "ValidateChartStructure", Err.Description
End Sub

Private Sub StyleChartBase(ByVal ch As Chart, ByVal title As String)
    On Error Resume Next
    ch.HasTitle = True
    ch.ChartTitle.Text = title
    ch.ChartTitle.Format.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = mText
    ch.ChartTitle.Format.TextFrame2.TextRange.Font.Size = 10
    ch.ChartTitle.Format.TextFrame2.TextRange.Font.Bold = msoTrue
    ch.ChartArea.Format.Fill.Visible = msoTrue
    ch.ChartArea.Format.Fill.Solid
    ch.ChartArea.Format.Fill.ForeColor.RGB = mWhite
    ch.PlotArea.Format.Fill.Visible = msoTrue
    ch.PlotArea.Format.Fill.Solid
    ch.PlotArea.Format.Fill.ForeColor.RGB = mWhite
    On Error GoTo 0
End Sub

Private Sub ApplySeriesFillColors(ByVal ch As Chart, ByVal colors As Variant)
    Dim i As Long
    On Error Resume Next
    For i = 1 To ch.SeriesCollection.Count
        If i - 1 <= UBound(colors) Then
            ch.SeriesCollection(i).Format.Fill.ForeColor.RGB = CLng(colors(i - 1))
        End If
    Next i
    On Error GoTo 0
End Sub

Private Sub BeginDebugLog(ByVal wb As Workbook)
    On Error Resume Next
    Set mDebugSheet = wb.Worksheets(DEBUG_SHEET)
    On Error GoTo 0

    If mDebugSheet Is Nothing Then
        Set mDebugSheet = wb.Worksheets.Add(Before:=wb.Worksheets(1))
        mDebugSheet.Name = DEBUG_SHEET
    End If

    mDebugSheet.Cells.Clear
    mDebugSheet.Range("A1:D1").Value = Array("Time", "Stage", "Detail", "Excel / Workbook")
    mDebugSheet.Range("A1:D1").Font.Bold = True
    mDebugSheet.Columns("A:D").ColumnWidth = 34
    mDebugRow = 2

    mDebugSheet.Cells(mDebugRow, 1).Value = Now
    mDebugSheet.Cells(mDebugRow, 2).Value = "Environment"
    mDebugSheet.Cells(mDebugRow, 3).Value = "Diagnostic build initialized"
    mDebugSheet.Cells(mDebugRow, 4).Value = "Excel " & Application.Version & "; Format " & wb.FileFormat & "; " & wb.Name
    mDebugRow = mDebugRow + 1
End Sub

Private Sub SetStage(ByVal stageName As String, Optional ByVal detail As String = "")
    mStage = stageName
    Application.StatusBar = "Arcfield dashboards: " & stageName & IIf(Len(detail) > 0, " - " & detail, "")
    Debug.Print Format$(Now, "hh:nn:ss"), stageName, detail

    On Error Resume Next
    If Not mDebugSheet Is Nothing Then
        mDebugSheet.Cells(mDebugRow, 1).Value = Now
        mDebugSheet.Cells(mDebugRow, 2).Value = stageName
        mDebugSheet.Cells(mDebugRow, 3).Value = detail
        mDebugRow = mDebugRow + 1
    End If
    On Error GoTo 0
End Sub

Private Sub LogTrace(ByVal detail As String)
    Debug.Print Format$(Now, "hh:nn:ss"), mStage, detail
    On Error Resume Next
    If Not mDebugSheet Is Nothing Then
        mDebugSheet.Cells(mDebugRow, 1).Value = Now
        mDebugSheet.Cells(mDebugRow, 2).Value = mStage
        mDebugSheet.Cells(mDebugRow, 3).Value = detail
        mDebugRow = mDebugRow + 1
    End If
    On Error GoTo 0
End Sub

Private Sub LogFailure(ByVal errNumber As Long, ByVal errDescription As String, ByVal errSource As String)
    On Error Resume Next
    If Not mDebugSheet Is Nothing Then
        mDebugSheet.Cells(mDebugRow, 1).Value = Now
        mDebugSheet.Cells(mDebugRow, 2).Value = "FAILED: " & mStage
        mDebugSheet.Cells(mDebugRow, 3).Value = "Error " & errNumber & ": " & errDescription
        mDebugSheet.Cells(mDebugRow, 4).Value = errSource
        mDebugSheet.Range("A" & mDebugRow & ":D" & mDebugRow).Interior.Color = RGB(255, 220, 220)
        mDebugSheet.Columns("A:D").AutoFit
    End If
    Debug.Print "FAILED", mStage, errNumber, errDescription, errSource
    On Error GoTo 0
End Sub

Public Sub ShowDashboardBuildLog()
    Dim ws As Worksheet
    Set ws = GetWorksheetIfExists(ThisWorkbook, DEBUG_SHEET)
    If ws Is Nothing Then
        MsgBox "No dashboard build log exists yet. Run BuildArcfieldDashboards first.", vbInformation
        Exit Sub
    End If
    ws.Visible = xlSheetVisible
    ws.Activate
End Sub

Public Sub TestDashboardSlicerEngine()
    Dim wb As Workbook
    Dim wsModel As Worksheet
    Dim wsTest As Worksheet
    Dim lo As ListObject
    Dim sc As SlicerCache

    On Error GoTo TestFail
    Set wb = ThisWorkbook
    InitColors
    BeginDebugLog wb
    SetStage "Slicer test", "Locating generated weekly model table"

    Set wsModel = GetWorksheetIfExists(wb, WEEKLY_MODEL_SHEET)
    If wsModel Is Nothing Then
        Err.Raise vbObjectError + 1400, "TestDashboardSlicerEngine", _
                  "Weekly Dashboard Data does not exist. Run BuildArcfieldDashboards first."
    End If

    On Error Resume Next
    Set lo = wsModel.ListObjects(WEEKLY_TABLE_NAME)
    On Error GoTo TestFail
    If lo Is Nothing Then
        Err.Raise vbObjectError + 1401, "TestDashboardSlicerEngine", _
                  "Table '" & WEEKLY_TABLE_NAME & "' was not found."
    End If

    Application.DisplayAlerts = False
    DeleteSheetIfExists wb, "Slicer Compatibility Test"
    Application.DisplayAlerts = True

    Set wsTest = wb.Worksheets.Add(After:=wb.Worksheets(wb.Worksheets.Count))
    wsTest.Name = "Slicer Compatibility Test"
    wsTest.Range("A1:F12").Interior.Color = mBluePale
    wsTest.Range("A1").Value = "If the slicer appears below, this Excel build supports the VBA slicer path used by the dashboard."

    SetStage "Slicer test", "Creating a Fiscal Year table slicer"
    Set sc = CreateTableSlicer(wb, lo, "Fiscal Year", wsTest, "TEST_FY", "Fiscal Year Test", "A3:C10", 1)

    SetStage "Slicer test", "SUCCESS"
    MsgBox "Slicer test passed. The VBA table-slicer engine is working on this Excel installation.", vbInformation, "Slicer Compatibility Test"
    Exit Sub

TestFail:
    Dim testErrNum As Long
    Dim testErrDesc As String
    Dim testErrSource As String
    testErrNum = Err.Number
    testErrDesc = Err.Description
    testErrSource = Err.Source
    LogFailure testErrNum, testErrDesc, testErrSource
    On Error Resume Next
    If Not mDebugSheet Is Nothing Then mDebugSheet.Visible = xlSheetVisible
    On Error GoTo 0
    MsgBox "Slicer test failed." & vbCrLf & vbCrLf & _
           "Stage: " & mStage & vbCrLf & _
           "Error " & testErrNum & ": " & testErrDesc & vbCrLf & _
           "Source: " & testErrSource & vbCrLf & vbCrLf & _
           "Send me this message and the last rows of the Dashboard Build Log sheet.", _
           vbCritical, "Slicer Compatibility Test"
End Sub

' ============================================================================
' Utility helpers
' ============================================================================

Private Function ColumnLetter(ByVal columnNumber As Long) As String
    Dim n As Long, result As String
    n = columnNumber
    result = ""
    Do While n > 0
        result = Chr$(65 + ((n - 1) Mod 26)) & result
        n = (n - 1) \ 26
    Loop
    ColumnLetter = result
End Function

Private Function HexColor(ByVal hexValue As String) As Long
    Dim s As String
    Dim rr As Long, gg As Long, bb As Long
    s = Replace$(hexValue, "#", "")
    rr = CLng("&H" & Mid$(s, 1, 2))
    gg = CLng("&H" & Mid$(s, 3, 2))
    bb = CLng("&H" & Mid$(s, 5, 2))
    HexColor = RGB(rr, gg, bb)
End Function
