#include <Arduino.h>
#include <cstring>
#include <driver/gpio.h>

constexpr bool LOOPBACK = false;
constexpr bool SHOW_POSITION = false;
constexpr unsigned RX_BAUD = 9600;
constexpr unsigned TX_BAUD = 9600;
constexpr int RX_PIN = 26;
constexpr int TX_PIN = 25;
constexpr unsigned STALE_MS = 3000;
constexpr char TEST_SENTENCE[] = "$GPRMC,000000.00,V,,,,,,,010100,,,N*7D\r\n";

struct Sentence {
    char text[83] = {};
    size_t size = 0;
    bool collecting = false;

    bool ingest(char ch) {
        bool complete = false;
        if (ch == '$') {
            size = 0;
            collecting = true;
        }
        if (collecting) {
            if (size < sizeof(text) - 1) {
                text[size++] = ch;
                text[size] = '\0';
                complete = ch == '\n';
                collecting = !complete;
            } else {
                collecting = false;
            }
        }
        return complete;
    }
};

int hexDigit(char ch) {
    const int value = ch >= '0' && ch <= '9'   ? ch - '0'
                      : ch >= 'A' && ch <= 'F' ? ch - 'A' + 10
                      : ch >= 'a' && ch <= 'f' ? ch - 'a' + 10
                                               : -1;
    return value;
}

bool checksumOK(const Sentence& sentence) {
    const char* star = strchr(sentence.text, '*');
    bool valid = star && star - sentence.text >= 7 && sentence.text[6] == ',' && strlen(star) == 5 && star[3] == '\r' && star[4] == '\n';
    if (valid) {
        const int hi = hexDigit(star[1]);
        const int lo = hexDigit(star[2]);
        unsigned checksum = 0;
        for (const char* ch = sentence.text + 1; ch < star && valid; ++ch) {
            valid = *ch >= ' ' && *ch <= '~';
            checksum ^= static_cast<unsigned char>(*ch);
        }
        valid = valid && hi >= 0 && lo >= 0 && checksum == unsigned(16 * hi + lo);
    }
    return valid;
}

void showPosition(const Sentence& sentence) {
    char utc[16] = {};
    char status = 0;
    char latitude[16] = {};
    char longitude[16] = {};
    char northSouth = 0;
    char eastWest = 0;
    if (strncmp(sentence.text + 3, "RMC,", 4) == 0) {
        const int fields =
            sscanf(sentence.text + 7, "%15[^,],%c,%15[^,],%c,%15[^,],%c", utc, &status, latitude, &northSouth, longitude, &eastWest);
        if (fields == 6 && status == 'A') {
            Serial.printf("POSITION %s %c, %s %c (degrees and decimal minutes)\n", latitude, northSouth, longitude, eastWest);
        } else {
            Serial.println("POSITION NO_FIX");
        }
    }
}

Sentence sentence;
unsigned good = 0;
unsigned bad = 0;
unsigned bytes = 0;
unsigned acceptedBytes = 0;
uint32_t lastGood = 0;
uint32_t lastStatus = 0;
uint32_t lastSend = 0;

void setup() {
    Serial.begin(115200);
    Serial2.begin(RX_BAUD, SERIAL_8N1, RX_PIN, -1);
    gpio_pullup_en(GPIO_NUM_26);
    if (LOOPBACK) {
        Serial1.begin(TX_BAUD, SERIAL_8N1, -1, TX_PIN);
    }
    lastGood = millis();
    Serial.printf("source=%s rx_baud=%u position=%s\n", LOOPBACK ? "LOOPBACK" : "GPS", RX_BAUD, SHOW_POSITION ? "LOCAL_ONLY" : "OFF");
}

void loop() {
    const uint32_t now = millis();
    if (LOOPBACK && now - lastSend >= 500) {
        lastSend = now;
        Serial1.print(TEST_SENTENCE);
    }
    for (unsigned budget = 0; budget < 64 && Serial2.available(); ++budget) {
        const char ch = static_cast<char>(Serial2.read());
        ++bytes;
        if (sentence.ingest(ch)) {
            if (checksumOK(sentence)) {
                ++good;
                acceptedBytes += sentence.size;
                lastGood = now;
                bool typeOK = true;
                for (unsigned i = 1; i < 6; ++i) {
                    const char c = sentence.text[i];
                    typeOK = typeOK && ((c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9'));
                }
                Serial.printf("CHECKSUM_OK type=%.5s chars=%u junk=%u\n", typeOK ? sentence.text + 1 : "OTHER", unsigned(sentence.size), bytes - acceptedBytes);
                if (SHOW_POSITION) {
                    showPosition(sentence);
                }
            } else {
                ++bad;
                Serial.printf("CHECKSUM_FAIL chars=%u junk=%u\n", unsigned(sentence.size), bytes - acceptedBytes);
            }
        }
    }
    if (now - lastStatus >= 1000) {
        lastStatus = now;
        const unsigned pendingBytes = sentence.collecting ? sentence.size : 0;
        const unsigned junk = bytes - acceptedBytes - pendingBytes;
        Serial.printf("status=%s bytes=%u ok=%u fail=%u junk=%u\n",
                      now - lastGood >= STALE_MS ? "STALE" : (good ? "RECENT" : "WAITING"),
                      bytes,
                      good,
                      bad,
                      junk);
    }
}
