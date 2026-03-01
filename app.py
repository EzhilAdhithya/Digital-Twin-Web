from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from safety import check_faults
import random
import time
import threading
from datetime import datetime
import serial
from safety import check_faults, MIN_VOLTAGE
from database import init_database, log_data

ser = None

app = Flask(__name__)
socketio = SocketIO(app, async_mode="threading")

USE_REAL_STM32 = False   # 🔁 Change to True when hardware ready
SERIAL_PORT = "COM5"     # Change later
BAUD_RATE = 115200

motor_status = [False, False, False]

sensor_data = {
    "voltage": 230,
    "m1": 0,
    "m2": 0,
    "m3": 0
}

alarms = []

def serial_reader():
    global sensor_data, ser

    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print("Connected to STM32")
    except Exception as e:
        print("Failed to connect:", e)
        return

    while True:
        try:
            line = ser.readline().decode().strip()
            values = line.split(",")

            if len(values) == 4:
                sensor_data["voltage"] = float(values[0])
                sensor_data["m1"] = float(values[1])
                sensor_data["m2"] = float(values[2])
                sensor_data["m3"] = float(values[3])

                faults = check_faults(sensor_data, motor_status)

                if faults:
                    for fault in faults:
                        alarms.append({
                            "message": fault,
                            "time": datetime.now().strftime("%H:%M:%S")
                        })

                log_data(sensor_data, motor_status)

                socketio.emit("update_data", {
                    "sensor": sensor_data,
                    "motors": motor_status,
                    "alarms": alarms[-5:]
                })

        except:
            pass

        socketio.sleep(1)   # 🔥 VERY IMPORTANT

@app.route("/")
def index():
    return render_template("index.html")

def sensor_simulation():
    while True:
        sensor_data["voltage"] = random.randint(190, 240)
        sensor_data["m1"] = round(random.uniform(0, 10), 2)
        sensor_data["m2"] = round(random.uniform(0, 10), 2)
        sensor_data["m3"] = round(random.uniform(0, 10), 2)

        faults = check_faults(sensor_data, motor_status)

        if faults:
            for fault in faults:
                alarms.append({
                    "message": fault,
                    "time": datetime.now().strftime("%H:%M:%S")
                })

        # ✅ LOG DATA HERE
        log_data(sensor_data, motor_status)

        socketio.emit("update_data", {
            "sensor": sensor_data,
            "motors": motor_status,
            "alarms": alarms[-5:]
        })

        socketio.sleep(1)

@socketio.on("toggle_motor")
def toggle_motor(data):
    global ser

    motor = data["motor"]

    if sensor_data["voltage"] < MIN_VOLTAGE:
        return

    motor_status[motor] = not motor_status[motor]

    # 🔴 SEND SERIAL COMMAND TO STM32
    if USE_REAL_STM32 and ser is not None:
        command = f"M{motor+1}:{int(motor_status[motor])}\n"
        ser.write(command.encode())
        print("Sent:", command.strip())

    socketio.emit("update_data", {
        "sensor": sensor_data,
        "motors": motor_status,
        "alarms": alarms[-5:]
    })

if __name__ == "__main__":

    init_database()

    if USE_REAL_STM32:
        print("Running in REAL STM32 mode")
        socketio.start_background_task(serial_reader)
    else:
        print("Running in SIMULATION mode")
        socketio.start_background_task(sensor_simulation)

    socketio.run(app, host="127.0.0.1", port=5000)