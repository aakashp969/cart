from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)
app.secret_key = 'secret123'

# Helper function to send OTP email
def send_otp_email(receiver_email, otp):
    sender_email = "aakashleo123a@gmail.com"              # Replace with your sender email
    sender_password = "kutqkiieyptzpmsz"        # Replace with your app password

    message = MIMEMultipart("alternative")
    message["Subject"] = "Your OTP Code for Password Reset"
    message["From"] = sender_email
    message["To"] = receiver_email

    text = f"Your OTP code for password reset is: {otp}\n\nIf you didn't request this, please ignore."
    part = MIMEText(text, "plain")
    message.attach(part)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, receiver_email, message.as_string())
        return True
    except Exception as e:
        print("Failed to send email:", e)
        return False

# Home redirects to login
@app.route('/')
def home():
    return redirect(url_for('user_login'))

# ================= User Authentication =================

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        cur.execute("INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)", 
                    (name, email, password, 'user'))
        conn.commit()
        conn.close()
        return redirect(url_for('user_login'))

    return render_template('user/register.html')

@app.route('/login', methods=['GET', 'POST'])
def user_login():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
        user = cur.fetchone()
        conn.close()

        if user:
            session['user_id'] = user[0]
            session['role'] = user[4]
            return redirect(url_for('admin_dashboard' if user[4] == 'admin' else 'dashboard'))
        else:
            error = "❌ Invalid email or password"

    return render_template('user/login.html', error=error)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('user_login'))

# =============== Forgot Password Flow ===============

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=?", (email,))
        user = cur.fetchone()
        conn.close()

        if user:
            otp = random.randint(100000, 999999)
            session['reset_email'] = email
            session['reset_otp'] = str(otp)
            # Send OTP email
            if send_otp_email(email, otp):
                flash("✅ OTP sent to your email.")
                return redirect(url_for('verify_otp'))
            else:
                error = "❌ Failed to send OTP email. Please try again later."
        else:
            error = "❌ Email not found."

    return render_template('user/forgot_password.html', error=error)

@app.route('/verify-otp', methods=['GET', 'POST'])
def verify_otp():
    error = None
    if 'reset_email' not in session:
        return redirect(url_for('forgot_password'))

    if request.method == 'POST':
        otp_input = request.form['otp']
        if otp_input == session.get('reset_otp'):
            return redirect(url_for('reset_password'))
        else:
            error = "❌ Invalid OTP."

    return render_template('user/verify_otp.html', error=error)

@app.route('/reset-password', methods=['GET', 'POST'])
def reset_password():
    if 'reset_email' not in session:
        return redirect(url_for('forgot_password'))

    error = None
    if request.method == 'POST':
        new_password = request.form['password']
        confirm_password = request.form['confirm_password']

        if new_password != confirm_password:
            error = "❌ Passwords do not match."
        else:
            conn = sqlite3.connect('database.db')
            cur = conn.cursor()
            cur.execute("UPDATE users SET password=? WHERE email=?", (new_password, session['reset_email']))
            conn.commit()
            conn.close()

            # Clear reset session info
            session.pop('reset_email', None)
            session.pop('reset_otp', None)

            flash("✅ Password reset successful! Please login.")
            return redirect(url_for('user_login'))

    return render_template('user/reset_password.html', error=error)

# ===================== USER PAGES ======================

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('user_login'))

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    products = cur.fetchall()
    conn.close()

    return render_template('user/dashboard.html', products=products)


@app.route('/product/<int:product_id>')
def product_detail(product_id):
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE id=?", (product_id,))
    product = cur.fetchone()
    conn.close()

    return render_template('user/product_detail.html', product=product)


@app.route('/add-to-cart', methods=['POST'])
def add_to_cart():
    if 'user_id' not in session:
        return redirect(url_for('user_login'))

    product_id = request.form['product_id']

    if 'cart' not in session:
        session['cart'] = []

    session['cart'].append(product_id)
    return redirect(url_for('dashboard'))


@app.route('/cart')
def view_cart():
    if 'user_id' not in session:
        return redirect(url_for('user_login'))

    cart_items = []
    if 'cart' in session:
        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        for pid in session['cart']:
            cur.execute("SELECT * FROM products WHERE id=?", (pid,))
            product = cur.fetchone()
            if product:
                cart_items.append(product)
        conn.close()

    return render_template('user/cart.html', cart_items=cart_items)


@app.route('/place-order')
def place_order():
    if 'user_id' not in session:
        return redirect(url_for('user_login'))

    if 'cart' in session and session['cart']:
        user_id = session['user_id']
        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        for pid in session['cart']:
            cur.execute("INSERT INTO orders (user_id, product_id, status) VALUES (?, ?, ?)", 
                        (user_id, pid, 'Order Placed'))
        conn.commit()
        conn.close()
        session.pop('cart')
        flash("✅ Your order has been placed successfully!")
        return redirect(url_for('my_orders'))

    return redirect(url_for('dashboard'))


@app.route('/my-orders')
def my_orders():
    if 'user_id' not in session:
        return redirect(url_for('user_login'))

    user_id = session['user_id']
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute('''
        SELECT orders.id, products.name, products.price, orders.status
        FROM orders
        JOIN products ON orders.product_id = products.id
        WHERE orders.user_id=?
    ''', (user_id,))
    orders = cur.fetchall()
    conn.close()

    return render_template('user/my_orders.html', orders=orders)

# ===================== ADMIN PAGES ======================

@app.route('/admin')
def admin_dashboard():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('user_login'))

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    products = cur.fetchall()
    conn.close()

    return render_template('admin/dashboard.html', products=products)


@app.route('/admin/add-product', methods=['GET', 'POST'])
def add_product():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('user_login'))

    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        description = request.form['description']
        image_url = request.form['image_url'] or 'https://via.placeholder.com/300x180?text=No+Image'

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        cur.execute("INSERT INTO products (name, price, description, image_url) VALUES (?, ?, ?, ?)",
                    (name, price, description, image_url))
        conn.commit()
        conn.close()

        flash('✅ Product added successfully!')
        return redirect(url_for('add_product'))  # Redirect to same page to show updated list

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    products = cur.fetchall()
    conn.close()

    return render_template('admin/add_product.html', products=products)


@app.route('/admin/view-orders')
def view_all_orders():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('user_login'))

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute('''
        SELECT orders.id, users.name, products.name, orders.status
        FROM orders
        JOIN users ON orders.user_id = users.id
        JOIN products ON orders.product_id = products.id
    ''')
    orders = cur.fetchall()
    conn.close()

    return render_template('admin/view_orders.html', orders=orders)


@app.route('/admin/view-customers')
def view_customers():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('user_login'))

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE role='user'")
    users = cur.fetchall()
    conn.close()

    return render_template('admin/view_customers.html', users=users)


@app.route('/admin/delete-product/<int:product_id>', methods=['POST'])
def delete_product(product_id):
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('user_login'))

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE id=?", (product_id,))
    conn.commit()
    conn.close()

    flash("🗑️ Product deleted successfully.")
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/edit-product/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        description = request.form['description']
        image_url = request.form['image_url']

        cur.execute("""
            UPDATE products 
            SET name=?, price=?, description=?, image_url=?
            WHERE id=?
        """, (name, price, description, image_url, product_id))
        conn.commit()
        conn.close()
        return redirect(url_for('admin_dashboard'))

    # GET request — fetch current product details
    cur.execute("SELECT * FROM products WHERE id=?", (product_id,))
    product = cur.fetchone()
    conn.close()

    return render_template('admin/edit_product.html', product=product)

# ===================== Run Flask ======================
if __name__ == '__main__':
    print("✅ Flask app starting...")
    app.run(host='0.0.0.0', port=5000, debug=True)