# WIMS Public-UAT | Invicti Finding(s) Review

## Affected URLs (Representative Evidence)

- https://fncs--uat.sandbox.my.site.com/wims/s/
- https://fncs--uat.sandbox.my.site.com/wims/.well-known/
- https://fncs--uat.sandbox.my.site.com/wims/login
- https://fncs--uat.sandbox.my.site.com/dataset/login?startURL=%2Fdataset%2Fsfsites%2F

## Table of Vulnerabilities

| Severity | Vulnerability | Status |
|---|---|---|
| Medium | Open Redirection (DOM based) (8 instances) | False Positive (proposed disposition) |

## Detailed Vulnerability Review

### WIMS Public-UAT

**1. Open Redirection (DOM based): False Positive**

These findings have been identified as False Positives. DOM-based open redirection occurs when an application uses unvalidated user input to redirect a user to an unauthorized external website. An example is where an attacker uses a trusted application URL to redirect a user to a fraudulent login page.

DAST tools may flag JavaScript-based navigation when client-side routing reads URL parameters or fragments and passes data to navigation functions such as `window.location.href` and `window.location.replace()`. This does not independently establish an open redirection vulnerability. In the `/wims/s/` and `/wims/.well-known/` responses, the `redirectOnLoad()` function specifies a predefined, same-origin Salesforce login URL. The `startURL` parameter contains the URL-encoded relative path of the originally requested resource. The latter response also appends the existing URL fragment to the predefined login URL, rather than using the fragment as the destination itself.

The responses associated with `/wims/login` and `/dataset/login` contain the JavaScript statement `top.location = self.location`, which attempts to prevent the login page from being embedded within another webpage. This functionality, known as frame busting, is further supported by the following HTTP response headers:

- `Content-Security-Policy: frame-ancestors 'none'`
- `X-Frame-Options: DENY`

The reviewed navigation functions are consistent with standard Salesforce authentication and frame-busting functionality. The supplied request and response data do not demonstrate that an attacker can control the destination to redirect a user to an unauthorized external website.

## HTTP Request and Response Data

The four representative captures cover the distinct request and response patterns observed across the eight findings. The excerpts retain captured HTTP headers and relevant response content, with lengthy tokens, cookie values, and unrelated HTML omitted. `[...]` denotes omitted content; line breaks and indentation have been reformatted for readability.

### 1. /wims/s/ (Vulnerability 8)

**HTTP Request**

```http
GET /wims/s/ HTTP/1.1
Host: fncs--uat.sandbox.my.site.com
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8
Accept-Language: en-us,en;q=0.5
Cache-Control: no-cache
Cookie: CookieConsentPolicy=0:1; BrowserId=[...]; LSKey-c$CookieConsentPolicy=0:1
Referer: https://fncs--uat.sandbox.my.site.com/wims/
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.0 Safari/537.36
```

**HTTP Response**

```http
HTTP/1.1 200 OK
Pragma: no-cache
Content-Security-Policy: upgrade-insecure-requests
Origin-Trial: [...]
Cache-Control: no-store, no-cache, max-age=0
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Strict-Transport-Security: max-age=63072000; includeSubDomains
Content-Type: text/html; charset=UTF-8
[...]

<script>
function redirectOnLoad() {
    if (this.SfdcApp && this.SfdcApp.projectOneNavigator) {
        SfdcApp.projectOneNavigator.handleRedirect(
            'https://fncs--uat.sandbox.my.site.com/wims/login?ec=302&startURL=%2Fwims%2Fs%2F'
        );
    } else {
        if (window.location.replace) {
            window.location.replace(
                'https://fncs--uat.sandbox.my.site.com/wims/login?ec=302&startURL=%2Fwims%2Fs%2F'
            );
        } else {
            window.location.href =
                'https://fncs--uat.sandbox.my.site.com/wims/login?ec=302&startURL=%2Fwims%2Fs%2F';
        }
    }
}
redirectOnLoad();
</script>
[...]
```

### 2. /wims/.well-known/ (Vulnerability 7)

**HTTP Request**

```http
GET /wims/.well-known/ HTTP/1.1
Host: fncs--uat.sandbox.my.site.com
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8
Accept-Language: en-us,en;q=0.5
Cache-Control: no-cache
Cookie: CookieConsentPolicy=0:1; BrowserId=[...]; LSKey-c$CookieConsentPolicy=0:1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.0 Safari/537.36
```

**HTTP Response**

```http
HTTP/1.1 401 Unauthorized
Strict-Transport-Security: max-age=63072000; includeSubDomains
Connection: close
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Content-Type: text/html; charset=UTF-8
Origin-Trial: [...]
Content-Security-Policy: upgrade-insecure-requests
Cache-Control: no-store, must-revalidate, no-cache, max-age=0, private
[...]

<script>
function redirectOnLoad() {
    var escapedHash = '';
    var url = 'https://fncs--uat.sandbox.my.site.com/wims/login?ec=302&inst=SK&startURL=%2Fwims%2F.well-known%2F';

    if (window.location.hash) {
        escapedHash = '%23' + window.location.hash.slice(1);
    }

    if (window.location.replace) {
        window.location.replace(url + escapedHash);
    } else {
        window.location.href = url + escapedHash;
    }
}
redirectOnLoad();
</script>
[...]
```

### 3. /wims/login (Vulnerability 3)

**HTTP Request**

```http
POST /wims/login HTTP/1.1
Host: fncs--uat.sandbox.my.site.com
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8
Accept-Language: en-us,en;q=0.5
Cache-Control: no-cache
Content-Length: 1941
Content-Type: application/x-www-form-urlencoded
Referer: https://fncs--uat.sandbox.my.site.com/wims/s/
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.0 Safari/537.36

oauth_token=&width=&serverid=&passwordShown=true&loginType=&loginURL=&hasRememberUn=true&qs=&lt=standard&height=&local=&startURL=%2Fwims%2Fs%2F&username=&display=page&useSecure=true&ExtraLog=[...]
[...]
```

**HTTP Response**

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8
Cache-Control: no-store, must-revalidate, no-cache, max-age=0, private
Referrer-Policy: strict-origin-when-cross-origin
Origin-Trial: [...]
X-Content-Type-Options: nosniff
Set-Cookie: CookieConsentPolicy=0:1; [...]
Set-Cookie: LSKey-c$CookieConsentPolicy=0:1; [...]
Set-Cookie: BrowserId=[...]
Content-Security-Policy: frame-ancestors 'none'; upgrade-insecure-requests
X-Frame-Options: DENY
Strict-Transport-Security: max-age=63072000; includeSubDomains
[...]

<script type="text/javascript">
if (self == top) {
    document.documentElement.style.visibility = 'visible';
} else {
    document.write = '';
    top.location = self.location;
    setTimeout(function(){document.body.innerHTML='';}, 1);
    window.self.onload=function(evt){document.body.innerHTML='';};
}
</script>

[...]

<form name="login" method="post" id="login_form"
      [...]
      action="https://fncs--uat.sandbox.my.site.com/wims/login"
      target="_top" [...]>

<input type="hidden" id="login_startUrl"
       name="startURL" value="/wims/s/" />

[...]
```

### 4. /dataset/login (Vulnerability 1)

**HTTP Request**

```http
GET /dataset/login?startURL=%2Fdataset%2Fsfsites%2F HTTP/1.1
Host: fncs--uat.sandbox.my.site.com
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8
Accept-Language: en-us,en;q=0.5
Cache-Control: no-cache
Referer: https://fncs--uat.sandbox.my.site.com/dataset/sfsites/
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.0 Safari/537.36
```

**HTTP Response**

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8
Cache-Control: no-store, must-revalidate, no-cache, max-age=0, private
Referrer-Policy: strict-origin-when-cross-origin
Origin-Trial: [...]
X-Content-Type-Options: nosniff
Set-Cookie: CookieConsentPolicy=0:1; [...]
Set-Cookie: LSKey-c$CookieConsentPolicy=0:1; [...]
Set-Cookie: BrowserId=[...]
Content-Security-Policy: frame-ancestors 'none'; upgrade-insecure-requests
X-Frame-Options: DENY
Strict-Transport-Security: max-age=63072000; includeSubDomains
[...]

<script type="text/javascript">
if (self == top) {
    document.documentElement.style.visibility = 'visible';
} else {
    [...]
    top.location = self.location;
    [...]
}
</script>

[...]

<form name="login" method="post" id="login_form"
      [...]
      action="https://fncs--uat.sandbox.my.site.com/dataset/login"
      target="_top" [...]>

<input type="hidden" id="login_startUrl"
       name="startURL" value="/dataset/sfsites/" />

[...]
```

## Supporting References

- [Salesforce: Redirect Users to Secure URLs](https://help.salesforce.com/s/articleView?id=sf.sso_provider_addl_params_redirect.htm&language=en_US&type=5)
- [OWASP: Clickjacking Defense Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html)
- [Invicti: Open Redirection (DOM based)](https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/open-redirection-dom-based)
- [PortSwigger: DOM-based open redirection](https://portswigger.net/web-security/dom-based/open-redirection)

## Draft Validation Note

False Positive is the proposed disposition. The supplied HTTP captures support the description of normal Salesforce behavior but do not independently establish that Invicti's reported external redirect cannot be reproduced. Retain the original evidence and any authorized retest results for the final disposition.
