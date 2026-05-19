import os
import string
import random
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash, abort

app = Flask(__name__)
app.secret_key = 'your_secret_key_here' # Needed for flash messages
DB_FILE = 'urls.db'

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            original_url TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

@app.route('/', methods=['GET', 'POST'])
def index():
    short_url = None
    if request.method == 'POST':
        original_url = request.form.get('long_url')
        if not original_url:
            flash('Please enter a URL.')
            return redirect(url_for('index'))
        
        # Make sure the URL has a scheme (http/https)
        if not original_url.startswith(('http://', 'https://')):
            original_url = 'http://' + original_url

        conn = get_db_connection()
        # Generate a unique short code
        while True:
            short_code = generate_short_code()
            existing = conn.execute('SELECT id FROM urls WHERE short_code = ?', (short_code,)).fetchone()
            if not existing:
                break
        
        conn.execute('INSERT INTO urls (short_code, original_url) VALUES (?, ?)', (short_code, original_url))
        conn.commit()
        conn.close()
        
        short_url = request.host_url + short_code

    return render_template('index.html', short_url=short_url)

@app.route('/<short_code>')
def redirect_url(short_code):
    conn = get_db_connection()
    url_data = conn.execute('SELECT original_url FROM urls WHERE short_code = ?', (short_code,)).fetchone()
    conn.close()
    
    if url_data:
        return redirect(url_data['original_url'])
    else:
        # If short code does not exist, show a friendly error
        flash('Invalid or expired short URL.')
        return render_template('index.html', error="The requested short link does not exist."), 404

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
