from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "notes.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
   
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            votes INTEGER DEFAULT 0
        )
    ''')
    
    try:
        cursor.executemany('''
            INSERT OR IGNORE INTO coffees (name, votes) VALUES (?, ?)
        ''', [('Espresso ☕', 0), ('Cappuccino 🥛', 0), ('Latte 🍂', 0), ('Cold Coffee ❄️', 0)])
    except sqlite3.Error:
        pass
        
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, name, votes FROM coffees ORDER BY votes DESC")
    coffees = cursor.fetchall()
    conn.close()
    return render_template('index.html', coffees=coffees)

@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
  
    cursor.execute("UPDATE coffees SET votes = votes + 1 WHERE id = ?", (coffee_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()  
    app.run(debug=True)