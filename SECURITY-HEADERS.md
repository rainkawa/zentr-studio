# ZenTR Studio — Security Headers

This project is currently developed and tested on localhost.

## Which file should be used?

- Netlify / Cloudflare Pages: `_headers`
- Apache hosting: `.htaccess`
- Nginx hosting: `nginx-security-headers.conf`

Do not install all three configurations on the same server.
Use only the configuration supported by the hosting provider.

## Headers included

- X-Content-Type-Options
- Referrer-Policy
- X-Frame-Options
- Permissions-Policy

## Intentionally deferred

### HTTPS and HSTS

Enable HTTPS redirection and HSTS only after:
1. The final domain is configured.
2. A valid TLS certificate is installed.
3. HTTP-to-HTTPS redirection is tested.
4. All site resources work over HTTPS.

### Content Security Policy (CSP)

A strict CSP is not enabled yet.

The current demo pages contain inline JavaScript, inline CSS,
and inline event handlers. A strict CSP could break these pages.

Before enabling CSP:
1. Move inline JavaScript into external files.
2. Remove inline event handlers.
3. Move inline CSS into external stylesheets where practical.
4. Define and test the required external resource origins.
5. Test CSP in report-only mode before enforcement.

Do not add `unsafe-eval`.

## Localhost limitation

Python's built-in HTTP server does not read `_headers`,
`.htaccess`, or Nginx configuration files.

These files become effective only when deployed to a compatible
server or hosting provider.

## Forms

The main contact form prepares a WhatsApp message.
Demo booking forms are demonstrations and do not create real bookings.
No server-side form processing or database is configured.
