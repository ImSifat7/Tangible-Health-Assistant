/*
 * Tangible Health Assistant - Arduino sketch
 *
 * Hardware: Arduino UNO + MFRC522 RFID reader + active buzzer
 *
 * Wiring (MFRC522 -> Arduino UNO):
 *   SDA  (SS)   -> D10
 *   SCK         -> D13
 *   MOSI        -> D11
 *   MISO        -> D12
 *   IRQ         -> (not connected)
 *   GND         -> GND
 *   RST         -> D9
 *   3.3V        -> 3.3V   (do NOT power from 5V)
 *
 * Buzzer:
 *   + (signal)  -> D8
 *   -           -> GND
 *
 * Serial protocol sent to host PC (one line per scan):
 *   UID:<HEX>     printed once per new card placed on the reader
 *
 * Requires the "MFRC522" library by GithubCommunity (Library Manager).
 */

#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN     10
#define RST_PIN     9
#define BUZZER_PIN  8

const unsigned long REMOVE_MS = 600;  // ms of no-read before card considered lifted
const unsigned long POLL_MS   =  80;

MFRC522 rfid(SS_PIN, RST_PIN);

String       lastUID   = "";
unsigned long lastSeen = 0;

String readUID() {
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) {
    return "";
  }
  String uid = "";
  for (byte i = 0; i < rfid.uid.size; i++) {
    if (rfid.uid.uidByte[i] < 0x10) uid += "0";
    uid += String(rfid.uid.uidByte[i], HEX);
  }
  uid.toUpperCase();
  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
  return uid;
}

void beep(int ms) {
  digitalWrite(BUZZER_PIN, HIGH);
  delay(ms);
  digitalWrite(BUZZER_PIN, LOW);
}

void setup() {
  Serial.begin(9600);
  SPI.begin();
  rfid.PCD_Init();
  pinMode(BUZZER_PIN, OUTPUT);
  digitalWrite(BUZZER_PIN, LOW);
}

void loop() {
  String uid = readUID();
  unsigned long now = millis();

  if (uid.length() > 0) {
    if (uid != lastUID) {
      lastUID = uid;
      Serial.print("UID:");
      Serial.println(uid);
      beep(80);
    }
    lastSeen = now;
  } else if (lastUID.length() > 0 && (now - lastSeen >= REMOVE_MS)) {
    lastUID = "";
  }

  delay(POLL_MS);
}
