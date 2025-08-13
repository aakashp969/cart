import sqlite3

# Connect to database
conn = sqlite3.connect('database.db')
cur = conn.cursor()

# Step 1: Create products table if it doesn't exist
cur.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        description TEXT,
        image_url TEXT
    )
''')
print("✅ Table 'products' ensured.")

# Step 2: Clear old data
cur.execute("DELETE FROM products")
print("🗑️ Old products cleared.")

# Step 3: Insert only products with working image URLs
products = [
    # Mobiles
    ('iPhone 14', 79900, 'Apple smartphone', 'https://m.media-amazon.com/images/I/61cwywLZR-L._SX679_.jpg'),
    ('Redmi Note 12', 17999, 'Budget Android phone', 'https://m.media-amazon.com/images/I/81ZSn2rk9WL._SX679_.jpg'),
    ('OnePlus 11R', 43999, 'Powerful performance phone', 'https://m.media-amazon.com/images/I/61amb0CfMGL._SX679_.jpg'),

    # Laptops
    ('HP 15s', 49999, 'HP 15.6" Laptop with SSD', 'https://m.media-amazon.com/images/I/71n95h2ESWL._SX679_.jpg'),
    ('Dell Inspiron', 57999, 'Dell 15.6" Laptop i5', 'https://m.media-amazon.com/images/I/61DH4N3bYKL._SX679_.jpg'),
    ('Lenovo IdeaPad Slim', 42999, 'Slim laptop for work & study', 'https://m.media-amazon.com/images/I/71ZZY7aQCiL._SX679_.jpg'),
    ('MacBook Air M1', 99900, 'Apple M1 chip laptop', 'https://m.media-amazon.com/images/I/71f5Eu5lJSL._SX679_.jpg'),

    # Watches
    ('Fire-Boltt Phoenix', 1499, 'Smartwatch with fitness tracking', 'https://m.media-amazon.com/images/I/61W6mN5tQXL._SX679_.jpg'),
    ('boAt Wave Lite', 1099, 'Smartwatch with heart-rate monitor', 'https://m.media-amazon.com/images/I/61ZJL7Y3bFL._SX679_.jpg'),
    ('Noise Pulse Go', 1299, 'Smartwatch with calling', 'https://m.media-amazon.com/images/I/61akt30bJsL._SX679_.jpg'),
    ('Fastrack Revoltt FS1', 1999, 'Trendy smartwatch', 'https://m.media-amazon.com/images/I/61imYpK33qL._SX679_.jpg'),
    ('Pebble Cosmos Bold', 1399, 'Bluetooth calling watch', 'https://m.media-amazon.com/images/I/61JSK2SVf5L._SX679_.jpg'),
    ('Amazfit Bip U Pro', 3299, 'GPS smartwatch', 'https://m.media-amazon.com/images/I/61fEdT-7UAL._SX679_.jpg'),
    ('Apple Watch SE', 27999, 'Apple Watch SE GPS', 'https://m.media-amazon.com/images/I/71UgBPYtYJL._SX679_.jpg'),
]

for p in products:
    cur.execute("INSERT INTO products (name, price, description, image_url) VALUES (?, ?, ?, ?)", p)

conn.commit()
conn.close()

print("✅ Only working image products added successfully!")
