# PortSwigger Lab: Unprotected Admin Functionality

- **Platform:** PortSwigger Web Security Academy (Apprentice)
- **Status:** Solved
- **Discovery:** Checked `/robots.txt`, which exposed `Disallow: /administrator-panel`.
- **Bug:** The admin panel relied on obscurity instead of enforcing server-side authentication and role checks.
- **Impact:** Any unauthenticated user could visit `/administrator-panel` and delete the user `carlos`.
- **Fix / Patch:** Enforce server-side authorization checks on every admin route (verify session and admin role before executing any action). Never rely on `robots.txt` for security.
