from flask import Flask, render_template, request, redirect
import sqlite3
from flask import session

  # required for session

app = Flask(__name__)
app.secret_key = "secret123" 
# 🔹 Database name
DB_NAME = 'bakery.db'

# 🔹 Create DB & table
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        email TEXT,
        password TEXT
    )
    ''')
    cur.execute('''
    CREATE TABLE IF NOT EXISTS orders (
         id INTEGER PRIMARY KEY AUTOINCREMENT,
         address TEXT,
         city TEXT,
         state TEXT,
         pincode TEXT,
         cake TEXT,
         category TEXT,
         quantity INTEGER,
         date TEXT,
         time TEXT,
         message TEXT,
         payment TEXT,
         instructions TEXT,
         alt_phone TEXT
        )
        ''')
    conn.commit()
    conn.close()

init_db()

# 🔹 Home page
@app.route('/')
def home():
    return render_template('index.html')


# 🔹 Signup
@app.route('/signup', methods=['POST'])
def signup():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, password))

    conn.commit()
    conn.close()

    return redirect('/')   # modal case


# 🔹 Login
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cur.fetchone()

    conn.close()

    if user:
        session['user'] = username 
        return redirect('/index1')   # ✅ success
    else:
        return "Invalid Username or Password"   # ✅ error


# 🔹 After login page
@app.route('/index1')
def index1():
    return render_template('index1.html')
@app.route('/order')
def order():
    return render_template('order.html')
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')   # 🔥 logout ke baad index.html
@app.route('/place_order', methods=['POST'])
def place_order():
    import sqlite3
    data = request.form

    conn = sqlite3.connect('bakery.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO orders 
        (address, city, state, pincode, cake, category, quantity, date, time, message, payment, instructions, alt_phone)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        data.get('address'),
        data.get('city'),
        data.get('state'),
        data.get('pincode'),
        data.get('cake'),
        data.get('category'),
        data.get('quantity'),
        data.get('date'),
        data.get('time'),
        data.get('message'),
        data.get('payment'),
        data.get('instructions'),
        data.get('alt_phone')
    ))

    conn.commit()
    conn.close()

    return redirect('/order')    # redirect mat karo
# 🔹 Run app
if __name__ == '__main__':
    app.run(debug=True)