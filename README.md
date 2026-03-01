# Anomolly Motor Monitoring System

A real-time web-based monitoring and control system for a 3-motor setup, featuring automated fault detection and data logging. The application is built with Flask and Flask-SocketIO, offering both a hardware integration mode (via STM32 microcontroller) and a software simulation mode.

## Features
- **Real-Time Monitoring**: View voltage and current readings from three separate motors.
- **Hardware & Simulation Modes**: Connect to a physical STM32 microcontroller via serial port, or run the app in a simulated environment using randomly generated sensor data.
- **Fault Detection**: Automatically detect safety conditions such as undervoltage (< 200V) and overcurrent (> 8A), stopping the affected motors and generating alarms.
- **Data Logging**: All sensor readings and motor states are continuously logged to an SQLite database (`motor_logs.db`).
- **Web Interface**: A responsive dashboard updated in real-time via WebSockets to display sensor data, motor status, and recent alarms, with controls to toggle motors.

## Project Structure
- `app.py`: The main Flask server and SocketIO event handler. Contains the serial reader and simulation logic.
- `safety.py`: Defines safety thresholds and logic for checking undervoltage and overcurrent faults.
- `database.py`: Handles SQLite database initialization and data logging functions.
- `templates/index.html`: The frontend user interface.
- `Static/style.css`: Styles for the frontend UI.

## Prerequisites
Ensure you have Python installed, along with the following packages:
```bash
pip install flask flask-socketio pyserial
```
*(SQLite3 is included in the Python Standard Library)*

## Getting Started

1. **Configure Hardware Mode (Optional)**:
   By default, the application runs in Simulation Mode. To run with actual hardware, open `app.py` and modify the following details at the top of the file:
   ```python
   USE_REAL_STM32 = True    # Change to True
   SERIAL_PORT = "COM5"     # Set to your specific serial port
   BAUD_RATE = 115200       # Set matching baud rate
   ```

2. **Run the Application**:
   Start the Flask application by running:
   ```bash
   python app.py
   ```

3. **View the Dashboard**:
   Open a web browser and navigate to:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Safety Thresholds
- **Minimum Voltage**: 200V (System prevents motor operation if voltage drops below this reference).
- **Maximum Motor Current**: 8A (Exceeding this triggers an overcurrent fault and disables the specific motor).
