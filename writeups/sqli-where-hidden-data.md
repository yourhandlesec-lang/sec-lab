# PortSwigger Lab: SQL Injection in WHERE Clause (Hidden Data)

- **Platform:** PortSwigger Web Security Academy (Apprentice)
- **Status:** Solved
- **Bug:** The `category` URL parameter was concatenated directly into the SQL `WHERE` clause.
- **Payload:** `Gifts'+OR+1=1--`
- **Impact:** Closes the string quote early, forces the condition to evaluate true (`OR 1=1`), and comments out `AND released = 1`, exposing unreleased products.
- **Fix / Patch:** Use parameterized queries (prepared statements) so user input is treated strictly as data, never SQL syntax.
