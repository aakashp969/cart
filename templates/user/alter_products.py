import sqlite3

conn = sqlite3.connect('database.db')
cur = conn.cursor()
cur.execute("ALTER TABLE products ADD COLUMN image_url TEXT")
conn.commit()
conn.close()
print("✅ image_url column added!")
