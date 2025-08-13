import sqlite3

conn = sqlite3.connect('database.db')
cur = conn.cursor()

products = [
    ('iPhone 14', 79900, 'Apple smartphone'),
    ('Samsung Galaxy S22', 72999, 'Samsung smartphone'),
    ('Redmi Note 12', 17999, 'Budget Android phone'),
    ('HP Laptop', 49999, '14-inch Laptop with SSD'),
]

for p in products:
    cur.execute("INSERT INTO products (name, price, description) VALUES (?, ?, ?)", p)

conn.commit()
conn.close()
print("✅ Sample products added successfully!")

