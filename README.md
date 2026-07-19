# esp32-simple-digital-twin

My first simple **digital twin**: a 3D ESP32 model in the browser that reflects the real
board's LED state in real time over serial. Second step after
[esp32-blink-serial](https://github.com/e21-AS/esp32-blink-serial).

## What it does

- the ESP32 blinks its onboard LED and reports its state (`LED=ON` / `LED=OFF`) over serial,
- a small Python/Flask app reads the serial port and exposes the current state,
- the browser shows a rotatable 3D model of the board with an indicator that blinks in sync with the physical LED.

A first, minimal step towards security-aware digital twins of physical devices.

## Hardware

- ESP32 DevKit (ESP-WROOM-32 module)
- microUSB cable (data-capable)

## Software

- Arduino IDE (board flashing)
- Python 3 + Flask + pyserial (web app)
- Google `<model-viewer>` (3D in the browser)
- Docker (optional, containerised web app)

## 3D model

3D model: "ESP32" by **Davyd Tovstyj** on Sketchfab, licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Source: https://sketchfab.com/3d-models/esp32-78c2b5a932a1463bbc6e8ada630a0545

## How to run (live, with the board)

1. Flash `firmware/esp32_main/esp32_main.ino` with the Arduino IDE, then close the Serial Monitor.
2. In `web/`: create a venv, `pip install -r requirements.txt`.
3. Set the correct COM port if needed (env `SERIAL_PORT`, default `COM3`).
4. `python app.py`, open `http://localhost:5000`.

The 3D model rotates and the indicator blinks in sync with the real LED.

## How to run (Docker, simulated data)

Docker on Windows can't access the COM port, so the container runs in simulation mode.

```
docker build -t esp32-twin .
docker run --rm -p 5000:5000 esp32-twin
```

The container runs as a non-root user (`appuser`).

## Data sources (`serial` vs `sim`)

The app picks its data source **once at startup**, from the `DATA_SOURCE` environment variable (default: `serial`):

- `serial` - reads the real board over the COM port (requires the ESP32 connected),
- `sim` - a fake data source generating `LED=ON` / `LED=OFF` (no hardware needed).

Run in simulation mode without the board (PowerShell):

```
$env:DATA_SOURCE="sim"
python app.py
```

**There is no automatic fallback to `sim` when the board is missing - this is deliberate.**
Without the board (in `serial` mode), the reader thread fails, the state is never updated
and the page shows *no data*. That is a feature, not a bug: a twin that silently swaps
real telemetry for made-up data is worse than one that honestly reports a lost signal.
Distinguishing *real* from *substituted* data matters for any security-aware twin.

## Project structure

- `firmware/` - the ESP32 sketch
- `web/` - Flask app, page, model
- `Dockerfile` - containerised web app (non-root, simulation mode)

## What I learned

- reporting device state over serial in a `KEY=VALUE` format,
- reading a serial port from Python and exposing it over HTTP,
- rendering and updating a 3D model in the browser,
- environment-based configuration (real vs simulated data source),
- containerising a web app and running it as a non-root user.

## Demo

<p align="center">
  <img src="assets/esp32_demo.gif" width="650" alt="ESP32 Demo">
  <br>
  <em>Live LED state mirrored by the browser twin</em>
</p>


**Full demo on YouTube:** https://youtu.be/b9LuSwHAm8Y

## Troubleshooting

- serial port busy: close the Arduino Serial Monitor (only one program can read the port).
- wrong COM port: set the `SERIAL_PORT` environment variable.
- model not showing: make sure the file is `.glb`/`.gltf` (model-viewer requirement).
- page shows *no data*: the board isn't connected (or the port is busy) and the app is in
  `serial` mode. Connect the board, or set `DATA_SOURCE=sim` to run without hardware.
  There is no automatic fallback - see "Data sources" above.

## License

Code: MIT (see LICENSE). 3D model: CC BY 4.0 (credited above).