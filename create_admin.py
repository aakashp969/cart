import sqlite3

# Connect to the database
conn = sqlite3.connect('database.db')
cur = conn.cursor()

# Check if admin already exists
cur.execute("SELECT * FROM users WHERE email = ?", ('admin@example.com',))
admin = cur.fetchone()

if admin:
    print("ℹ️ Admin already exists. Skipping creation.")
else:
    cur.execute("INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
                ('Admin', 'admin@example.com', 'admin123', 'admin'))
    conn.commit()
    print("✅ Admin account created.")

conn.close()
