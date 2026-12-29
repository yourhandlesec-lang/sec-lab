# PortSwigger Lab: Stored XSS into HTML Context (Nothing Encoded)

- **Platform:** PortSwigger Web Security Academy (Apprentice)
- **Status:** Alert triggered live (`alert(1)` executed in browser)
- **Bug:** The blog comment field stored raw HTML/JavaScript and rendered it unencoded to every visitor.
- **Payload:** `<script>alert(1)</script>`
- **Impact:** Unlike Reflected XSS (crafted link), Stored XSS fires automatically for every user visiting the page.
- **Fix / Patch:** HTML-encode untrusted output on render, sanitize rich HTML if needed, and enforce a strict `Content-Security-Policy` (CSP).
