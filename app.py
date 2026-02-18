from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect("ration.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS distribution (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ration_card TEXT,
        rice REAL,
        wheat REAL,
        date TEXT,
        synced INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()

init_db()


# Home Page
@app.route('/')
def index():
    conn = sqlite3.connect("ration.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM distribution")
    data = cursor.fetchall()
    conn.close()
    return render_template("index.html", data=data)


# Add Distribution
@app.route('/add', methods=['POST'])
def add():
    card = request.form['card']
    rice = request.form['rice']
    wheat = request.form['wheat']

    conn = sqlite3.connect("ration.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO distribution (ration_card, rice, wheat, date)
    VALUES (?, ?, ?, ?)
    """, (card, rice, wheat, datetime.now()))

    conn.commit()
    conn.close()

    return redirect('/')


# Simulate Auto Sync
@app.route('/sync')
def sync():
    conn = sqlite3.connect("ration.db")
    cursor = conn.cursor()

    cursor.execute("UPDATE distribution SET synced = 1")
    conn.commit()
    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
