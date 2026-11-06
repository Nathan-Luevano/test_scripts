# STARS / OSA — SonarQube Findings Review

**Review date:** November 5, 2026  
**Application:** STARS  
**Component / repository:** OSA (verify full repository name)  
**Review type:** Preliminary source-code review  
**Proposed disposition for both findings:** Accepted Risk — pending authorized approval

> These are proposed dispositions, not confirmed security validations or evidence of formal risk-owner approval. The user-enumeration submission originally requested a False Positive classification; changing it to Accepted Risk requires reviewer agreement.

## 1. CSRF Protection — `OsaSecurityConfig.java`

**Finding:** Make sure disabling Spring Security's CSRF protection is safe here.  
**Proposed disposition:** Accepted Risk.  
**Application:** STARS / OSA.  
**Source repository:** STARS-OSA-REST (insert verified repository URL when available).

### Detailed Vulnerability / Security Hotspot Review

This issue has been identified for Accepted Risk. The finding concerns the disabling of [Cross-Site Request Forgery (CSRF)](https://owasp.org/www-community/attacks/csrf) protection within the `OsaSecurityConfig.java` class. CSRF attacks occur when an attacker causes an authenticated user's browser to submit an unintended request to a web application. According to the application team, CSRF protection is intentionally disabled within the local development environment on government-furnished equipment and remains enabled in higher environments, including INTEG, UAT, DEMO, and PROD. Source code review identified that the `filterChain()` method conditionally disables CSRF based on the active [Spring profile](https://docs.spring.io/spring-boot/reference/features/profiles.html), while configuring Spring Security's [`CookieCsrfTokenRepository`](https://docs.spring.io/spring-security/reference/servlet/exploits/csrf.html) when the development condition is not satisfied.

The review also identified a separate security filter chain for the `/rp/api/v.1.0/notification` endpoint, where CSRF protection is explicitly disabled, along with endpoint exclusions for `/authenticate` and the notification path. These exclusions are distinct from the development-only configuration and form part of the accepted risk. The notification filter chain requires authenticated requests and incorporates a pre-authentication filter, providing an authentication control independent of CSRF validation. Based on the application's environment-specific configuration, enabled CSRF protection in higher environments for the primary filter chain, and the identified endpoint-level authentication control, the finding is recommended for Accepted Risk. This disposition acknowledges the remaining CSRF exposure associated with explicitly excluded endpoints rather than assuming those endpoints are protected by CSRF tokens.

### Code snippets to screenshot

**A. Development profile condition and non-DEV CSRF setup** — capture the original source around:

```java
if (Constants.PROFILE_DEV.endsWith(activeSpringProfile)) {
    http.csrf(AbstractHttpConfigurer::disable);
}
```

```java
.csrfTokenRepository(CookieCsrfTokenRepository.withHttpOnlyFalse())
.ignoringRequestMatchers("/authenticate", "/rp/api/v.1.0/notification")
```

**B. Notification endpoint exception** — capture the separate `apiFilterChain()` containing:

```java
http.securityMatcher("/rp/api/v.1.0/notification")
    .csrf(AbstractHttpConfigurer::disable)
```

## 2. User Enumeration — `UserService.java`

**Finding:** Make sure allowing user enumeration is safe here.  
**Proposed disposition:** Accepted Risk (developer originally requested False Positive).  
**Request date:** November 2, 2026.

### Detailed Vulnerability / Security Hotspot Review

This issue has been identified for Accepted Risk. The finding concerns the potential for [user enumeration](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/03-Identity_Management_Testing/04-Testing_for_Account_Enumeration_and_Guessable_User_Account), where differences in authentication behavior could allow an attacker to determine whether a user account exists. A review of `UserService.java` identified that the `loadUserDetails()` method processes a Spring Security [`PreAuthenticatedAuthenticationToken`](https://docs.spring.io/spring-security/site/docs/current/api/org/springframework/security/web/authentication/preauth/PreAuthenticatedAuthenticationToken.html), which supports authentication workflows involving an external identity provider such as eAuth. The application also utilizes `OsaPreAuthenticationFilter.java` to retrieve identity information from the incoming request, while `OsaUserDetails.java` represents the authenticated user within the application's security context.

The application team indicated that generic exception language is used without exposing account details in authentication failure messages. Source code review confirmed that unsuccessful user lookup results in a generic `UsernameNotFoundException` containing the message "User Details Not Found," rather than identifying a specific account. Additionally, access to the eAuth environment is restricted through VPN access, reducing exposure to unauthenticated external users. Although the pre-authentication filter also contains an alternative username/password retrieval path, the identified generic failure handling and restricted access provide supporting controls for the proposed Accepted Risk disposition. This determination acknowledges the residual possibility of account enumeration through differences in authentication responses rather than classifying the finding as a confirmed False Positive.

### Code snippets to screenshot

**A. User lookup and generic failure** — capture `UserService.java` around:

```java
PlatformLogger.logError("User Details Not Found");
throw new UsernameNotFoundException("User Details Not Found");
```

**B. Pre-authentication identity extraction** — capture `OsaPreAuthenticationFilter.java` around:

```java
String principal = request.getHeader(Constants.HDR_USDA_EAUTH_ID);
if (principal != null) {
    this.setEauthLogin(true);
    return principal;
}
principal = request.getParameter("username");
```

**C. User representation** — capture `OsaUserDetails.java` around `getUsername()` and `getAuthorities()`.

---

**Review note:** Accepted Risk is the proposed technical disposition, not proof of formal risk-owner approval. The notification endpoint's authentication requirement does not itself establish CSRF immunity, and generic exceptions alone do not establish uniform HTTP responses. Source excerpts are locators for screenshots, not independently verified verbatim copies.
