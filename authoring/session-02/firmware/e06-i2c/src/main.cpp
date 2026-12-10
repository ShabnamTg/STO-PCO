#include <Arduino.h>
#include <Wire.h>

constexpr uint8_t ADDRESS = 0x23;
constexpr uint8_t MODE = 0x20;
constexpr unsigned REPORT_MS = 500;
constexpr unsigned WAIT_MS = MODE == 0x23 ? 24 : 180;
constexpr uint8_t ADDR_LOW = 0x23;
constexpr uint8_t ADDR_HIGH = 0x5C;
constexpr int ADC_PIN = 34;
constexpr float DARK_MV = 300;
constexpr float LIGHT_MV = 2000;

static_assert(MODE == 0x20 || MODE == 0x23, "Use one-time H-Res or L-Res.");
static_assert(LIGHT_MV > DARK_MV, "Use different ordered calibration points.");

bool waiting = false;
uint32_t started = 0;

uint8_t probe(uint8_t address) {
    Wire.beginTransmission(address);
    return Wire.endTransmission();
}

void setup() {
    Serial.begin(115200);
    analogReadResolution(12);
    analogSetPinAttenuation(ADC_PIN, ADC_11db);
    Wire.begin(21, 22, 100000);
    Wire.setTimeOut(25);
    Serial.println("SCAN: seven-bit addresses");
    for (uint8_t address = 8; address < 120; ++address) {
        if (probe(address) == 0) {
            Serial.printf("ACK 0x%02X\n", address);
        }
    }
    Serial.println("ms,address,raw,lux,ldr_mV,index_pct,status");
}

void report(uint32_t now, const char* status, int raw = -1) {
    const float mv = analogReadMilliVolts(ADC_PIN);
    const float index = mv >= 200 && mv <= 2400 ? 100 * (mv - DARK_MV) / (LIGHT_MV - DARK_MV) : NAN;
    Serial.printf("%lu,0x%02X,", (unsigned long) now, ADDRESS);
    if (raw >= 0) {
        const float lux = raw / 1.2f;
        Serial.printf("%d,%.1f,", raw, lux);
    } else {
        Serial.print("nan,nan,");
    }
    Serial.printf("%.0f,%.1f,%s\n", mv, index, status);
}

void loop() {
    const uint32_t now = millis();
    if (!waiting && now - started >= max(REPORT_MS, WAIT_MS)) {
        Wire.beginTransmission(ADDRESS);
        Wire.write(MODE);
        const uint8_t result = Wire.endTransmission();
        started = millis();
        if (result == 0) {
            waiting = true;
        } else {
            const uint8_t other = ADDRESS == ADDR_LOW ? ADDR_HIGH : ADDR_LOW;
            const bool wrongAddress = (result == 2 || result == 3) && probe(other) == 0;
            report(now, wrongAddress ? "NACK" : "BUS_ERROR");
        }
    } else if (waiting && now - started >= WAIT_MS) {
        waiting = false;
        if (Wire.requestFrom(ADDRESS, uint8_t(2)) == 2) {
            const int high = Wire.read();
            const int raw = (high << 8) | Wire.read();
            report(now, "OK", raw);
        } else {
            report(now, "BUS_ERROR");
        }
    }
}
