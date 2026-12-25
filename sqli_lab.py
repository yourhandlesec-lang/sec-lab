import sqlite3

# Create a tiny in-memory database (disappears when the script closes)
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
cursor.execute("INSERT INTO users VALUES ('admin', 'SuperSecret123')")
conn.commit()

def vulnerable_login(username, password):
    # BUG: gluing user input directly into SQL
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    print(f"[DEBUG QUERY] {query}")
    return cursor.execute(query).fetchone()

def patched_login(username, password):
    # FIX: parameterized query (? keeps input as data, not SQL code)
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    return cursor.execute(query, (username, password)).fetchone()

user = input("Username: ")
pw = input("Password: ")

print("\n--- Testing VULNERABLE login ---")
print("LOGIN SUCCESS!" if vulnerable_login(user, pw) else "Access denied.")

print("\n--- Testing PATCHED login ---")
print("LOGIN SUCCESS!" if patched_login(user, pw) else "Access denied.")
