import sqlite3
from datetime import datetime

DB_NAME = "motor_logs.db"

def init_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            voltage REAL,
            m1 REAL,
            m2 REAL,
            m3 REAL,
            motor1_status INTEGER,
            motor2_status INTEGER,
            motor3_status INTEGER
        )
    """)

    conn.commit()
    conn.close()


def log_data(sensor_data, motor_status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO logs 
        (timestamp, voltage, m1, m2, m3, motor1_status, motor2_status, motor3_status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        sensor_data["voltage"],
        sensor_data["m1"],
        sensor_data["m2"],
        sensor_data["m3"],
        int(motor_status[0]),
        int(motor_status[1]),
        int(motor_status[2])
    ))

    conn.commit()
    conn.close()