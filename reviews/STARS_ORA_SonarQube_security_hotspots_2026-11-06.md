# STARS / ORA — SonarQube Security Hotspot Review

Working technical review • 2026-11-06 • Based on supplied source-code screenshots; deployment and runtime behavior not independently tested.

## Findings summary

| Hotspot | Evidence | Preliminary review |
|---|---|---|
| Explicitly specify HTTP methods | Multiple ORA controller `@RequestMapping` declarations lack `method` | Valid configuration concern; determine intended verbs and remediate or document exceptions |
| Disabling CSRF | `OsaSecurityConfig.java` has DEV-conditional disablement but also notification-specific unconditional disablement | Developer's DEV-only explanation does not cover every chain |
| Enabling CORS | DEV-profile CORS bean allows wildcard origin patterns, methods and headers, with credentials | Verify profile isolation and whether broad DEV access is acceptable |
| User enumeration | Generic failure message in `UserService.java`, but success log contains eAuth unique ID | External response behavior and logging policy still need verification |

## HTTP method hotspots — screenshot evidence

- `StoresController.java`, lines 28–32: `@RequestMapping("/stores")` on `init(...)`.
- `SupplementalInformationController.java`, lines 41–45: `@RequestMapping("/supplementalInformation")` on `init(...)`.
- `SalesInformationController.java`, lines 36–40: `@RequestMapping("/salesInformation")` on `init(...)`.
- `UserController.java`, lines 25–29: `@RequestMapping("/userData")` on `getUserData(...)`.
- `UserController.java`, lines 69–74: `@RequestMapping("/keepAlive")` on `keepAlive(...)`.
- Additional screenshots in the prior batch show unrestricted mappings in `OwnershipInformationPart2Controller.java` (`/ownershipInformationPart2`, lines 33–36), `ReviewAndSubmitController.java` (`/reviewAndSubmit`, lines 55–58, and `/confirmation`, lines 196–200), and `PdfController.java` (`/generateTerms`, lines 36–38, and `/generate252R`, lines 50–53).

Spring MVC mappings without a method restriction can match multiple HTTP verbs. Confirm intended verbs, whether handlers have side effects, and whether Spring Security or upstream gateways restrict methods. `SalesInformationController.java` lines 62–65 and `SupplementalInformationController.java` lines 72–75 use `@PostMapping` for save operations; `OwnershipInformationPart2Controller.java` lines 63–66 likewise explicitly uses POST. These do not resolve the unrestricted mappings elsewhere.

**Suggested review wording:** The ORA controllers contain multiple request mappings without explicit HTTP method restrictions. Although several save operations already use POST-specific mappings, the initialization, document-generation, and utility endpoints remain broadly mapped. Each endpoint should declare its intended HTTP method and be validated for authorization, side effects, and compatibility before the hotspot is closed.

## CSRF — `OsaSecurityConfig.java`

- Approximately lines 72–79: `@Order(1)` security chain matching `/rp/api/v.1.0/notification` calls `.csrf(AbstractHttpConfigurer::disable)` with no apparent DEV-profile condition.
- Approximately lines 90–103: `@Order(2)` chain checks `Constants.PROFILE_DEV.endsWith(activeSpringProfile)` before disabling CSRF; the unusual `endsWith` comparison needs validation against actual active profile values.
- Non-DEV branch configures `CookieCsrfTokenRepository.withHttpOnlyFalse()` and excludes `/authenticate` and `/rp/api/v.1.0/notification` via `ignoringRequestMatchers`.

**Assessment:** The code partially supports the explanation that CSRF is disabled in DEV, but it does not establish that all endpoints have CSRF protection in higher environments. Inspect the notification and authentication handlers, their credential mechanisms, and the actual deployed profile values. Do not record an approved accepted risk without authorized sign-off.

## CORS — `OsaSecurityConfig.java`

Approximately lines 180–192: `@Profile(Constants.PROFILE_DEV)` bean configures `setAllowedOriginPatterns(List.of("*"))`, `setAllowedMethods(List.of("*"))`, `setAllowedHeaders(List.of("*"))`, `setAllowCredentials(true)`, and `/**` scope.

**Assessment:** The profile annotation appears to constrain this bean to DEV, but actual deployment profiles and any other CORS configurations must be checked. Broad credentialed CORS is a residual risk even in DEV; restrict trusted origins where possible.

## User enumeration — `UserService.java`

The reviewed `loadUserDetails(PreAuthenticatedAuthenticationToken token)` method logs and throws generic “User Details Not Found” on failure, but the successful authentication log contains `userInfoDto.getEauthUniqueId()`. A generic exception string alone does not prove user enumeration is impossible.

**Validate:** Who constructs and verifies the preauthenticated token; whether error status/body/timing reveals account existence; whether the test-related lookup path is DEV-only; and whether eAuth identifier logging is permitted.

## Additional observations from screenshots

- `UserController.java` lines 29–35 and 61–65 returns customer number, application context and `sessionId`. Confirm response necessity, authentication, cache controls, and session handling.
- `StoresController.java` lines 31–35 uses a supplied `customerNumber` to retrieve application/store information; verify binding to the authenticated principal.
- `SalesInformationController.java` lines 39–48 and `SupplementalInformationController.java` lines 44–52 load store data using supplied `storeId`; verify object-level authorization.
- `SalesInformationController.java` lines 64–76 and `SupplementalInformationController.java` lines 74–105 save user-submitted store information and log store/customer identifiers. Verify ownership checks, validation, and logging policy.
- `ReviewAndSubmitController.java` lines 119–175 handles application submission and updates submit state. Confirm server-side authorization and anti-CSRF coverage for state-changing requests.
- `PdfController.java` lines 36–41 and 50–64 exposes PDF generation endpoints; verify intended methods and access control.
- `@Auditable` annotations appear on several handlers but do not independently establish authorization or full audit coverage.

## Closure checklist

1. Match each SonarQube hotspot to the precise source file and flagged line.
2. Specify expected HTTP methods and test rejected methods.
3. Verify filter-chain ordering and request matcher coverage.
4. Confirm DEV, INTEG, UAT, DEMO and PROD profile values.
5. Inspect `/authenticate` and notification endpoint authentication and CSRF exposure.
6. Test CORS headers per environment.
7. Verify authentication error behavior and store/customer ownership checks.
8. Document disposition, evidence, residual risk, and authorized risk owner separately for each finding.

**Evidence limitation:** These are preliminary observations from supplied screenshots, not a completed repository-wide or runtime security assessment.
