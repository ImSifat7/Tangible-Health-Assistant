# Tangible Health Assistant

A tangible user interface for age-based health guidance using **RFID + Arduino**. Tap a physical card representing a disease, and the system plays spoken health advice tailored to an age group. No screen, no keyboard — built for users with low digital literacy.

Originally developed as an HCI course project at **American International University-Bangladesh (AIUB)** — see the full poster: [`docs/poster.pdf`](docs/poster.pdf).

---

## How it works

Each of the six RFID cards represents a disease (Diabetes, Asthma, Heart, Fever, Blood Pressure, Cold). The MFRC522 reader scans the card's UID; an Arduino UNO forwards it over USB serial to a Python program, which plays the matching audio file through the computer speakers.

**Interaction model**

- **Tap a card** → plays guidance for age group **1–10** of that disease.
- **Tap the same card again** → advances to the next age group (11–20, 21–30, …, 51–60, then wraps).
- **Tap a different card** → switches disease and resets the age to 1–10.

A short buzzer beep confirms every successful scan.

---

## Hardware

| Component | Notes |
|---|---|
| Arduino UNO | Any genuine or clone UNO with USB serial |
| MFRC522 RFID reader | 13.56 MHz module |
| Active buzzer | For scan feedback |
| 6 × MIFARE RFID cards / tokens | One per disease |
| Computer with speakers | Windows (current build) |

### Wiring (MFRC522 → Arduino UNO)

| MFRC522 | UNO |
|---|---|
| SDA (SS) | D10 |
| SCK | D13 |
| MOSI | D11 |
| MISO | D12 |
| RST | D9 |
| GND | GND |
| 3.3V | **3.3V only — do not use 5V** |

Buzzer: `+` → **D8**, `-` → GND.

---

## Software setup

### 1. Upload the Arduino sketch

1. Install [Arduino IDE](https://www.arduino.cc/en/software).
2. In **Tools → Manage Libraries…** install **"MFRC522"** by *GithubCommunity*.
3. Open [`arduino/tangible_health/tangible_health.ino`](arduino/tangible_health/tangible_health.ino).
4. Pick **Tools → Board → Arduino Uno**, set the correct **Port**, then **Upload**.
5. Close the Arduino IDE so it releases the serial port.

### 2. Run the Python app

Requires **Python 3.8+** on Windows (uses `winsound`).

```bash
pip install -r requirements.txt
python health_assistant.py
```

The script auto-detects the Arduino's COM port. Override with an argument if needed:

```bash
python health_assistant.py COM7
```

### 3. Register your RFID cards

The default UIDs in `health_assistant.py` are for the original cards. If you use different ones, identify each card's UID with the helper:

```bash
python tools/scan_uid.py
```

Tap each card and copy the printed UID into the `DISEASE_CARDS` dictionary in `health_assistant.py`.

---

## Project layout

```
TangibleHealthAssistant/
├── health_assistant.py            # main Python program
├── requirements.txt               # pyserial
├── arduino/
│   └── tangible_health/
│       └── tangible_health.ino    # Arduino sketch (MFRC522 + buzzer)
├── tools/
│   └── scan_uid.py                # helper to discover card UIDs
├── sounds/                        # 6 disease folders × 6 age WAV files
│   ├── asthma/age{1..6}.wav
│   ├── bp/age{1..6}.wav
│   ├── cold/age{1..6}.wav
│   ├── diabetes/age{1..6}.wav
│   ├── fever/age{1..6}.wav
│   └── heart/age{1..6}.wav
└── docs/
    └── poster.pdf                 # original HCI course poster
```

---

## Cross-platform notes

The Python app currently uses `winsound` for WAV playback, which is **Windows-only**. To run on macOS or Linux, replace the `play()` function with a cross-platform backend such as `pygame.mixer` or `playsound`. The Arduino sketch and serial protocol are platform-independent.

---

## Authors

Group 2 — HCI course, AIUB:
- Md Sifat Hosen
- Md. Shakil Mia
- Afsana Mimi
- Sabrina Azad

Supervisor: **Prof. Dr. M. F. Mridha**.

---

## License

MIT — see [LICENSE](LICENSE).
