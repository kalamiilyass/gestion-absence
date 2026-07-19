import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS attendance (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, date TEXT NOT NULL, time TEXT NOT NULL)')
    conn.commit()
    conn.close()

def record_attendance(name):
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()
    
    # 1. نشوفو واش ديجا تسجل اليوم
    import datetime
    today = datetime.date.today().strftime('%Y-%m-%d')
    cursor.execute('SELECT * FROM attendance WHERE name = ? AND date = ?', (name, today))
    
    # 2. إلا ما كانش كاين، عاد نسجلوه
    if cursor.fetchone() is None:
        cursor.execute('INSERT INTO attendance (name, date, time) VALUES (?, ?, ?)', 
                       (name, today, datetime.datetime.now().strftime('%H:%M:%S')))
        conn.commit()
        print(f"تم تسجيل حضور جديد لـ: {name}")
    
    conn.close()
def get_all_attendance():
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM attendance')
    rows = cursor.fetchall()
    print("\n--- قائمة الحضور ---")
    for row in rows:
        print(f"الاسم: {row[0]} | التاريخ: {row[1]} | الوقت: {row[2]}")
    conn.close()