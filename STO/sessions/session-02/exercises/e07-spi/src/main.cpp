#include <Arduino.h>
#include <MFRC522.h>
#include <SPI.h>
#include <driver/gpio.h>

constexpr int WIRED_CS = 5; // Shared-bus example: CS1 = 5, CS2 = 32, CS3 = 33.
constexpr int CS_PIN = 5;
constexpr int RESET_PIN = 27;

MFRC522 reader(CS_PIN, RESET_PIN);

void setup() {
    Serial.begin(115200);
    pinMode(WIRED_CS, OUTPUT);
    digitalWrite(WIRED_CS, HIGH);
    SPI.begin(18, 19, 23, CS_PIN);
    gpio_pulldown_en(GPIO_NUM_19);
    reader.PCD_Init();
    Serial.println("RC522 ready for VersionReg and tag trials");
}

void loop() {
    const byte version = reader.PCD_ReadRegister(MFRC522::VersionReg);
    Serial.printf("VersionReg=0x%02X\n", version);
    if (version != 0x00 && version != 0xFF && reader.PICC_IsNewCardPresent() && reader.PICC_ReadCardSerial()) {
        Serial.print("UID=");
        for (byte index = 0; index < reader.uid.size; ++index) {
            Serial.printf("%s%02X", index == 0 ? "" : "-", reader.uid.uidByte[index]);
        }
        Serial.println();
        reader.PICC_HaltA();
        reader.PCD_StopCrypto1();
    }
    delay(500);
}
