import sqlite3
import json
import sys

def migrate():
    # 1. Connect to (or create) the database file
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # 2. Create the Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL,
            failed_attempts INTEGER DEFAULT 0,
            department TEXT
        )
    ''')

    # Databases created before the department column existed get it added here.
    columns = [row[1] for row in cursor.execute("PRAGMA table_info(users)")]
    if "department" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN department TEXT")

    # 3. Load data from your existing users.json
    ok = True
    try:
        with open("users.json", "r") as file:
            data = json.load(file)
            users_list = data["users"]
        
        # 4. Insert users into the new SQL table
        for user in users_list:
            # We use .get() so if 'password' is missing, it looks for 'password_hash'
            # If both are missing, it defaults to None instead of crashing
            raw_password = user.get('password') or user.get('password_hash')

            cursor.execute('''
                INSERT OR IGNORE INTO users (username, password_hash, role, status, failed_attempts)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                user['username'], 
                raw_password, 
                user['role'], 
                user['status'], 
                user.get('failed_attempts', 0) # Default to 0 if not found
            ))
        
        conn.commit()
        print("✅ Migration Successful: users.db created and populated.")
    
    except FileNotFoundError:
        print("❌ Error: users.json not found.")
        ok = False
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        ok = False
    finally:
        conn.close()
    return ok

if __name__ == "__main__":
    # A failed migration must stop a Docker build instead of passing silently.
    sys.exit(0 if migrate() else 1)
