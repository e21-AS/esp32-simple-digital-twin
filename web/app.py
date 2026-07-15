import os
import threading
import time
from flask import Flask, render_template, jsonify
from collections import deque

app = Flask(__name__)

# current state
state = {"led": "OFF"}
# keeps only the last 15 lines - older ones drop out automatically
log = deque(maxlen=15) 

# configuration: read from environment variables
DATA_SOURCE = os.environ.get("DATA_SOURCE", "serial")
SERIAL_PORT = os.environ.get("SERIAL_PORT", "COM3") # change depending on the COM port used
BAUD = 115200

# read data from ESP32 board
def read_serial():
    import serial # import here so 'sim' mode doesn't require the pyserial library
    ser = serial.Serial(SERIAL_PORT, BAUD, timeout=1)
    while True:
        line = ser.readline().decode(errors="ignore").strip()
        if line.startswith("LED="):
            state["led"] = line.split("=", 1)[1]
            log.append(line)

# fake data source (no hardware needed)
def simulate():
    while True:
        state["led"] = "ON"
        log.append("LED=ON")
        time.sleep(0.5)
        state["led"] = "OFF"
        log.append("LED=OFF")
        time.sleep(0.5)

# ENDPOINTS
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/state")
def get_state():
    return jsonify(state)

@app.route("/log")
def get_log():
    return jsonify({"lines": list(log)}) # 'deque' to list, because 'jsonify' can't serialise a 'deque'

# run the reader in the background
target = simulate if DATA_SOURCE == "sim" else read_serial
threading.Thread(target=target, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)