from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('flowers_store.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    # ดึงข้อมูลมาโชว์ที่หน้าเว็บ
    flowers = conn.execute('SELECT * FROM Flowers').fetchall()
    conn.close()
    return render_template('index.html', flowers=flowers)

if __name__ == '__main__':
    app.run(debug=True)