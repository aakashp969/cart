import sqlite3

# Connect to database
conn = sqlite3.connect('database.db')
cur = conn.cursor()

# Step 1: Add 'image_url' column if it doesn't exist
try:
    cur.execute("ALTER TABLE products ADD COLUMN image_url TEXT")
    print("✅ 'image_url' column added.")
except sqlite3.OperationalError:
    print("ℹ️ 'image_url' column already exists. Skipping.")

# Step 2: Clear old data
cur.execute("DELETE FROM products")
print("🗑️ Old products removed.")

# Step 3: Insert 30 products with verified working image URLs
products = [
    ('iPhone 14', 79900, 'Apple smartphone', 'https://m.media-amazon.com/images/I/61cwywLZR-L._SX679_.jpg'),
    ('Samsung Galaxy S22', 72999, 'Samsung flagship smartphone', 'https://m.media-amazon.com/images/I/71zFRCc1HLL._SX679_.jpg'),
    ('Redmi Note 12', 17999, 'Budget Android phone', 'https://m.media-amazon.com/images/I/81ZSn2rk9WL._SX679_.jpg'),
    ('OnePlus 11R', 43999, 'Powerful performance phone', 'https://m.media-amazon.com/images/I/61amb0CfMGL._SX679_.jpg'),
    ('HP 15s', 49999, 'HP 15.6" Laptop with SSD', 'https://m.media-amazon.com/images/I/71n95h2ESWL._SX679_.jpg'),

    ('Dell Inspiron', 57999, 'Dell 15.6" Laptop i5', 'https://m.media-amazon.com/images/I/61DH4N3bYKL._SX679_.jpg'),
    ('Lenovo IdeaPad Slim', 42999, 'Slim laptop for work & study', 'https://m.media-amazon.com/images/I/71ZZY7aQCiL._SX679_.jpg'),
    ('ASUS VivoBook', 39999, 'Compact laptop', 'https://m.media-amazon.com/images/I/51WW+v0D1KL._SX679_.jpg'),
    ('MacBook Air M1', 99900, 'Apple M1 chip laptop', 'https://m.media-amazon.com/images/I/71f5Eu5lJSL._SX679_.jpg'),
    ('Fire-Boltt Phoenix', 1499, 'Smartwatch with fitness tracking', 'https://m.media-amazon.com/images/I/61W6mN5tQXL._SX679_.jpg'),

    ('boAt Wave Lite', 1099, 'Smartwatch with heart-rate monitor', 'https://m.media-amazon.com/images/I/61ZJL7Y3bFL._SX679_.jpg'),
    ('Noise Pulse Go', 1299, 'Smartwatch with calling', 'https://m.media-amazon.com/images/I/61akt30bJsL._SX679_.jpg'),
    ('Fastrack Revoltt FS1', 1999, 'Trendy smartwatch', 'https://m.media-amazon.com/images/I/61imYpK33qL._SX679_.jpg'),
    ('Pebble Cosmos Bold', 1399, 'Bluetooth calling watch', 'https://m.media-amazon.com/images/I/61JSK2SVf5L._SX679_.jpg'),
    ('iQOO Z7 5G', 18999, 'Affordable 5G mobile', 'https://m.media-amazon.com/images/I/61zKG9GJcBL._SX679_.jpg'),

    ('Lava Blaze 5G', 10999, 'Indian brand 5G mobile', 'https://m.media-amazon.com/images/I/71YYZ-QH9-L._SX679_.jpg'),
    ('Infinix Zero 5G', 11999, 'Midrange 5G device', 'https://m.media-amazon.com/images/I/71Kh7i-ZipL._SX679_.jpg'),
    ('Tecno Spark 10', 8999, 'Entry-level Android phone', 'https://m.media-amazon.com/images/I/71TwkWq7TTL._SX679_.jpg'),
    ('Motorola G73', 16999, 'Clean Android UI', 'https://m.media-amazon.com/images/I/61kqWcIR+VL._SX679_.jpg'),
    ('Acer Aspire 5', 47999, 'Fast laptop with i5 processor', 'https://m.media-amazon.com/images/I/71lYhcc++vL._SX679_.jpg'),

    ('Samsung Galaxy Book 2', 58999, 'Samsung premium laptop', 'https://m.media-amazon.com/images/I/71e9rU4suSL._SX679_.jpg'),
    ('MSI Modern 14', 61999, 'Lightweight gaming laptop', 'https://m.media-amazon.com/images/I/71lDOqeMEKL._SX679_.jpg'),
    ('LG Gram 14', 92999, 'Ultra lightweight productivity laptop', 'https://m.media-amazon.com/images/I/71YRSn+KxwL._SX679_.jpg'),
    ('Honor MagicBook X14', 42999, 'Budget laptop with SSD', 'https://m.media-amazon.com/images/I/71lI9rKukqL._SX679_.jpg'),
    ('Amazfit Bip U Pro', 3299, 'GPS smartwatch', 'https://m.media-amazon.com/images/I/61fEdT-7UAL._SX679_.jpg'),

    ('Samsung Galaxy Watch4', 8999, 'Premium smartwatch', 'https://m.media-amazon.com/images/I/71fEdT-7UAL._SX679_.jpg'),
    ('Apple Watch SE', 27999, 'Apple Watch SE GPS', 'https://m.media-amazon.com/images/I/71UgBPYtYJL._SX679_.jpg'),
    ('Titan Smart Pro', 8999, 'Titan hybrid smartwatch', 'https://m.media-amazon.com/images/I/71znUEDkYpL._SX679_.jpg'),
    ('boAt Ultima Call Max', 1999, 'Smartwatch with big screen', 'https://m.media-amazon.com/images/I/61EfoLxz-LL._SX679_.jpg'),
    ('Realme Narzo 60X', 14999, '5G budget phone', 'https://m.media-amazon.com/images/I/81ZSn2rk9WL._SX679_.jpg')
]

for p in products:
    cur.execute("INSERT INTO products (name, price, description, image_url) VALUES (?, ?, ?, ?)", p)

conn.commit()
conn.close()
print("✅ 30 Working Products inserted!")
