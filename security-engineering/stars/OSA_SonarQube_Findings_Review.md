# STARS / OSA — SonarQube Findings Review

**Review date:** November 5, 2026  
**Application:** STARS  
**Component / repository:** OSA (verify full repository name)  
**Review type:** Preliminary source-code review  
**Proposed disposition for both findings:** Accepted Risk — pending authorized approval

> These are proposed dispositions, not confirmed security validations or evidence of formal risk-owner approval. The user-enumeration submission originally requested a False Positive classification; changing it to Accepted Risk requires reviewer agreement.

## 1. CSRF Protection — `OsaSecurityConfig.java`

**Finding:** Make sure disabling Spring Security's CSRF protection is safe here.  
**SonarQube location:** Approximately line 93.  
**Request date / severity:** Verify against the original request and SonarQube record.  
**Developer justification:** CSRF is disabled only for local DEV on government-furnished equipment; enabled in INTEG, UAT, DEMO and PROD.  
**Proposed status:** Accepted Risk — pending approval.

### Detailed Vulnerability / Security Hotspot Review

This issue has been identified for proposed Accepted Risk. The finding concerns the disabling of Cross-Site Request Forgery (CSRF) protection within the `OsaSecurityConfig.java` class. According to the application team, CSRF protection is disabled only within the local development environment on government-furnished equipment and remains enabled in higher environments, including INTEG, UAT, DEMO, and PROD.

A review of the code identified that CSRF protection is conditionally disabled based on the active Spring profile, while `CookieCsrfTokenRepository` is configured when the development condition is not met. However, an additional security filter chain disables CSRF protection for the `/rp/api/v.1.0/notification` endpoint regardless of environment. Based on the application's justification and the identified configuration, the finding is recommended for Accepted Risk, pending confirmation of the endpoint's security controls and approval by the appropriate risk owner.

### Code screenshots to capture

1. **`OsaSecurityConfig.java`, original lines 87–113:** DEV profile condition and non-DEV CSRF configuration, including the endpoint exclusions.
2. **`OsaSecurityConfig.java`, original lines 72–79:** Higher-priority notification endpoint filter chain that disables CSRF.
3. **Optional, original lines 180–192:** DEV-scoped CORS configuration; context only, not proof of CSRF protection.

**Code anchors (verify against unchanged source):**

```java
if (Constants.PROFILE_DEV.endsWith(activeSpringProfile)) {
    http.csrf(AbstractHttpConfigurer::disable);
}
```

```java
http.securityMatcher("/rp/api/v.1.0/notification")
    .csrf(AbstractHttpConfigurer::disable);
```

```java
.csrfTokenRepository(CookieCsrfTokenRepository.withHttpOnlyFalse())
.ignoringRequestMatchers("/authenticate", "/rp/api/v.1.0/notification")
```

**Outstanding validation:** Confirm the `PROFILE_DEV` constant and deployed profiles; verify whether notification and authentication endpoints use browser-sent credentials; document the endpoint exceptions in the scope of risk acceptance.

## 2. User Enumeration — `UserService.java`

**Finding:** Make sure allowing user enumeration is safe here.  
**SonarQube location:** Approximately line 97.  
**Request date:** November 2, 2026.  
**Severity:** Verify against SonarQube.  
**Developer justification:** Generic exception messages are logged without exposing user information or PII. The developer requested False Positive.  
**Proposed status:** Accepted Risk — pending reviewer agreement and approval.

### Detailed Vulnerability / Security Hotspot Review

This issue has been identified for proposed Accepted Risk. The finding concerns potential user enumeration within the `UserService.java` class, specifically the `loadUserDetails()` method. According to the application team, the finding does not expose user information or personally identifiable information (PII), as the application utilizes generic exception messages when user information cannot be retrieved.

A review of the code identified that the application retrieves user information through a pre-authenticated authentication token. When a user is not found, the application logs a generic error and throws a `UsernameNotFoundException` containing the message "User Details Not Found," without directly exposing account information. However, the handling of authentication failures and externally observable responses has not been independently verified. Based on the application's justification and the existing exception-handling logic, the finding is recommended for Accepted Risk, pending confirmation of authentication controls and approval by the appropriate risk owner.

### Code screenshots to capture

1. **`UserService.java`, original lines 77–89:** `loadUserDetails()`, pre-authenticated token extraction and user lookup branches.
2. **`UserService.java`, original lines 90–99:** Success/failure handling, logging and `UsernameNotFoundException`; include SonarQube marker if visible.
3. **`UserService.java`, original lines 104–119:** `findOrAddByEauthId()` retrieval and user creation.

**Code anchors (verify against unchanged source):**

```java
final String principal = (String) token.getPrincipal();
final String credential = (String) token.getCredentials();
```

```java
PlatformLogger.logError("User Details Not Found");
throw new UsernameNotFoundException("User Details Not Found");
```

```java
PlatformLogger.logInfo("Successfully Authenticated user with Eauth: "
    + userInfoDto.getEauthUniqueId());
```

**Outstanding validation:** Determine where the pre-authenticated principal is verified, whether different failures yield distinguishable external responses, whether the test-related lookup is available outside DEV, and whether logging `eAuthUniqueId` complies with policy. The success log contains a user identifier, so the developer's blanket statement about logging should be clarified.

---

## Submission checklist

- [ ] Verify repository name, request metadata and SonarQube severity/priority.
- [ ] Capture screenshots from the original, unmodified source code.
- [ ] Review the additional CSRF endpoint exception and authentication-response behavior.
- [ ] Confirm that Accepted Risk is the intended disposition for user enumeration rather than the developer-requested False Positive.
- [ ] Obtain and record authorized risk-owner approval before marking either finding formally accepted.
