"""
Tangible Health Assistant
-------------------------
No age token required. Each disease card acts as its own "master key":

    Tap a card             -> plays that disease at age 1-10
    Tap the same card      -> advances to the next age group
    Tap a different card   -> switches disease, resets to age 1-10
"""

import os
import sys
import time

import serial
import serial.tools.list_ports
import winsound

BAUD_RATE = 9600

AGE_GROUPS = ["1-10", "11-20", "21-30", "31-40", "41-50", "51-60"]

DISEASE_CARDS = {
    "C38E1505": ("Diabetes",      "sounds/diabetes"),
    "83FBF827": ("Asthma",        "sounds/asthma"),
    "13E91E05": ("Heart",         "sounds/heart"),
    "23BD1805": ("Fever",         "sounds/fever"),
    "13171905": ("BloodPressure", "sounds/bp"),
    "336D1905": ("Cold",          "sounds/cold"),
}


def find_arduino_port():
    if len(sys.argv) > 1:
        return sys.argv[1]
    for p in serial.tools.list_ports.comports():
        if "arduino" in (p.description or "").lower():
            return p.device
    return None


def play(path):
    if not os.path.exists(path):
        print(f"  [missing] {path}")
        return
    winsound.PlaySound(None, winsound.SND_PURGE)
    winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)


def main():
    port = find_arduino_port()
    if not port:
        print("No Arduino serial port found. Plug in the UNO and re-run.")
        sys.exit(1)

    ser = serial.Serial(port, BAUD_RATE, timeout=1)
    time.sleep(2)
    ser.reset_input_buffer()

    print(f"Tangible Health Assistant ready on {port}.")
    print("Tap a card to start, tap it again to advance the age group.")
    print("Tap a different card to switch disease. Ctrl+C to quit.\n")

    current_uid = None
    age_index = 0

    try:
        while True:
            raw = ser.readline().decode(errors="ignore").strip()
            if not raw.startswith("UID:"):
                continue
            uid = raw[4:].replace(" ", "").upper()

            if uid not in DISEASE_CARDS:
                print(f"  [unknown card] UID={uid}  -- add it to DISEASE_CARDS")
                continue

            if uid == current_uid:
                age_index = (age_index + 1) % len(AGE_GROUPS)
            else:
                current_uid = uid
                age_index = 0

            disease, folder = DISEASE_CARDS[uid]
            audio_file = os.path.join(folder, f"age{age_index + 1}.wav")
            print(f"  {disease:<14} | age {AGE_GROUPS[age_index]:<6} | "
                  f"{os.path.basename(audio_file)}")
            play(audio_file)

    except KeyboardInterrupt:
        print("\nShutting down.")
    finally:
        winsound.PlaySound(None, winsound.SND_PURGE)
        ser.close()


if __name__ == "__main__":
    main()
