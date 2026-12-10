#include <Arduino.h>

constexpr int ADC_PIN = 34;
constexpr unsigned WINDOW = 1;
constexpr unsigned SAMPLE_MS = 20;
constexpr unsigned REPORT_MS = 200;
constexpr float SUPPLY_MV = 3300;
constexpr float FIXED_OHMS = 10000;
constexpr float DARK_MV = 300;
constexpr float LIGHT_MV = 2000;
enum class DacMode { OFF, LED_SWEEP, ADC_SELFTEST };
constexpr DacMode DAC_MODE = DacMode::OFF;
constexpr unsigned DAC_STEP = 16;
constexpr int DAC_HOLD_CODE = -1; // LED mode: -1 sweeps; 0..255 holds a code.
constexpr int DAC_PIN = 25;
constexpr unsigned DAC_MAX_CODE = 255;
constexpr unsigned DAC_SETTLE_MS = 20;
constexpr unsigned LED_STEP_MS = 2000;
static_assert(DAC_STEP >= 1 && DAC_STEP <= DAC_MAX_CODE, "Use a DAC step of 1..255.");
static_assert(DAC_HOLD_CODE >= -1 && DAC_HOLD_CODE <= int(DAC_MAX_CODE),
              "Use -1 for a sweep or hold a code of 0..255.");
static_assert(WINDOW >= 1 && WINDOW <= 64, "Use a window of 1..64 samples.");
static_assert(LIGHT_MV > DARK_MV, "Use different ordered calibration points.");

float samples[WINDOW] = {};
unsigned position = 0;
unsigned count = 0;
float sum = 0;
uint32_t lastSample = 0;
uint32_t lastReport = 0;
unsigned dacCode = 0;

bool adcInRange(float mv) {
    return mv >= 200 && mv <= 2400 && mv < SUPPLY_MV;
}

constexpr float idealDacMillivolts(unsigned code) {
    return code * SUPPLY_MV / DAC_MAX_CODE;
}

void setup() {
    Serial.begin(115200);
    analogReadResolution(12);
    analogSetPinAttenuation(ADC_PIN, ADC_11db);
    switch (DAC_MODE) {
    case DacMode::OFF:
        Serial.println("ms,counts,mV,mean_mV,resistance_ohm,index_pct,status");
        break;
    case DacMode::LED_SWEEP:
        Serial.println("dac_code,ideal_mV");
        break;
    case DacMode::ADC_SELFTEST:
        Serial.println("dac_code,ideal_mV,adc_mV,delta_mV,status");
        break;
    }
}

void reportDacSweep(uint32_t now, bool selfTest) {
    const unsigned interval = selfTest ? REPORT_MS : LED_STEP_MS;
    if (now - lastReport >= interval) {
        lastReport = now;
        const unsigned code = !selfTest && DAC_HOLD_CODE >= 0 ? unsigned(DAC_HOLD_CODE) : dacCode;
        dacWrite(DAC_PIN, code);
        const float ideal = idealDacMillivolts(code);
        if (selfTest) {
            delay(DAC_SETTLE_MS);
            const float measured = analogReadMilliVolts(ADC_PIN);
            Serial.printf("%u,%.1f,%.0f,%+.1f,%s\n", code, ideal, measured,
                          measured - ideal, adcInRange(measured) ? "OK" : "INVALID_RANGE");
        } else {
            Serial.printf("%u,%.1f\n", code, ideal);
        }
        if (dacCode == DAC_MAX_CODE) {
            dacCode = 0;
        } else {
            const unsigned nextCode = dacCode + DAC_STEP;
            dacCode = nextCode < DAC_MAX_CODE ? nextCode : DAC_MAX_CODE;
        }
    }
}

void sampleDivider(uint32_t now) {
    if (now - lastSample >= SAMPLE_MS) {
        lastSample = now;
        const unsigned raw = analogRead(ADC_PIN);
        const float mv = analogReadMilliVolts(ADC_PIN);
        const bool valid = adcInRange(mv);
        if (valid) {
            sum -= count == WINDOW ? samples[position] : 0;
            samples[position] = mv;
            sum += mv;
            position = (position + 1) % WINDOW;
            if (count < WINDOW) {
                ++count;
            }
        } else {
            position = 0;
            count = 0;
            sum = 0;
        }
        if (now - lastReport >= REPORT_MS) {
            lastReport = now;
            Serial.printf("%lu,%u,%.0f,", (unsigned long) now, raw, mv);
            if (count == WINDOW) {
                const float mean = sum / WINDOW;
                const float resistance = FIXED_OHMS * (SUPPLY_MV / mean - 1);
                const float index = 100 * (mean - DARK_MV) / (LIGHT_MV - DARK_MV);
                Serial.printf("%.1f,%.0f,%.1f,OK\n", mean, resistance, index);
            } else {
                Serial.printf("nan,nan,nan,%s\n", valid ? "FILLING" : "INVALID_RANGE");
            }
        }
    }
}

void loop() {
    const uint32_t now = millis();
    if (DAC_MODE != DacMode::OFF) {
        reportDacSweep(now, DAC_MODE == DacMode::ADC_SELFTEST);
    } else {
        sampleDivider(now);
    }
}
