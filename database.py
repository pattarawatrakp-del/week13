import sqlite3

# สร้างไฟล์ฐานข้อมูล
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# สร้างตารางเก็บข้อมูลดอกไม้
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Flowers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL
    )
''')

# ใส่ข้อมูลตัวอย่าง
cursor.execute("INSERT INTO Flowers (name, price, stock) VALUES ('Red Rose', 50.0, 10)")
cursor.execute("INSERT INTO Flowers (name, price, stock) VALUES ('Tulip', 35.0, 20)")

conn.commit()
conn.close()
print("สร้างฐานข้อมูลสำเร็จ!")