# PortSwigger Lab: Reflected XSS into HTML Context (Nothing Encoded)

- **Platform:** PortSwigger Web Security Academy (Apprentice)
- **Status:** Solved
- **Bug:** The blog search parameter was echoed directly back into the HTML page without encoding special characters.
- **Payload:** `<script>alert(1)</script>`
- **Impact:** Allows attackers to execute arbitrary JavaScript in a victim's browser via a crafted link (e.g., session hijacking or unauthorized actions).
- **Fix / Patch:** HTML-encode all untrusted output (e.g., convert `<` to `&lt;` and `>` to `&gt;`) and enforce a strict `Content-Security-Policy` (CSP) header as defense-in-depth.
