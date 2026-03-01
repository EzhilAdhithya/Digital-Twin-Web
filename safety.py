MAX_CURRENT = 8
MIN_VOLTAGE = 200

def check_faults(sensor_data, motor_status):
    faults = []

    if sensor_data["voltage"] < MIN_VOLTAGE:
        faults.append("Undervoltage Detected")

    for i in range(1, 4):
        if sensor_data[f"m{i}"] > MAX_CURRENT:
            faults.append(f"Motor {i} Overcurrent")
            motor_status[i-1] = False

    return faults