# PortSwigger Lab: SQL Injection Login Bypass

- **Platform:** PortSwigger Web Security Academy (Apprentice)
- **Status:** Solved
- **Bug:** The `username` field on the login form was interpolated directly into the SQL query without parameterization.
- **Payload:** `administrator'--` (with any arbitrary password)
- **Impact:** Closes the username string early and comments out the password check, granting full login access as `administrator`.
- **Fix / Patch:** Use parameterized queries (prepared statements) and never concatenate user input into SQL statements.
