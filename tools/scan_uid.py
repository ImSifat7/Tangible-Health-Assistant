"""
Helper: print every UID the Arduino reports, so you can fill in the
DISEASE_CARDS map / AGE_TOKEN_UID in health_assistant.py.

Usage:
    python tools/scan_uid.py COM5
    (defaults to COM5 if no argument given)
"""

import sys
import time

import serial

port = sys.argv[1] if len(sys.argv) > 1 else "COM5"

with serial.Serial(port, 9600, timeout=1) as ser:
    time.sleep(2)
    ser.reset_input_buffer()
    print(f"Listening on {port}. Tap RFID cards. Ctrl+C to quit.\n")
    try:
        while True:
            line = ser.readline().decode(errors="ignore").strip()
            if line.startswith("UID:"):
                print(line[4:].replace(" ", "").upper())
    except KeyboardInterrupt:
        print("\nDone.")
