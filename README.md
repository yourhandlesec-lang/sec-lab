# sec-lab

Hands-on cybersecurity, defensive scripting, and security fundamentals labs by Paul Fosuhene.

## Projects
- `host_check.py` — Safe host reachability checker using `subprocess.run` argument lists to prevent command injection.
- `port_scan.py` — Local TCP port scanner for inspecting exposed services (`127.0.0.1` only).
- `header_check.py` — HTTP security header inspector (HSTS, CSP, X-Frame-Options, X-Content-Type-Options).
- `sqli_lab.py` — SQL injection vulnerable vs. patched demo using parameterized queries (`sqlite3`).
- `password_lab.py` — Salted `scrypt` password hashing and constant-time verification (`hmac.compare_digest`).
- `prompt_guard_lab.py` — Simulated indirect prompt injection and least-privilege tool allowlist defense.
