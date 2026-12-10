#pragma once
#include <cstdint>

struct MockWire {
    bool connected = true;
    unsigned address = 0;
    unsigned moduleAddress = 0x23;
    unsigned byteIndex = 0;
    unsigned requestCount = 0;
    unsigned transferMs = 0;

    void begin(int, int, int) {
    }
    void setTimeOut(unsigned) {
    }
    void beginTransmission(unsigned target) {
        address = target;
    }
    void write(unsigned) {
    }
    int endTransmission() {
        clockMs += transferMs;
        return connected && address == moduleAddress ? 0 : 2;
    }
    int requestFrom(uint8_t, uint8_t count) {
        ++requestCount;
        byteIndex = 0;
        return connected ? count : 0;
    }
    int read() {
        return byteIndex++ == 0 ? 0x02 : 0x58;
    }
};

inline MockWire Wire;
