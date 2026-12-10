#include "../firmware/e06-i2c/src/main.cpp"

#include <cassert>

int main() {
    millivolts = 1100;
    setup();
    clockMs = 500;
    Wire.transferMs = 1;
    loop();
    assert(Wire.requestCount == 0);
    clockMs = 680;
    loop();
    assert(Wire.requestCount == 0);
    clockMs = 681;
    loop();
    assert(Wire.requestCount == 1);
    Wire.transferMs = 0;
    clockMs = 1001;
    Wire.moduleAddress = 0x5C;
    loop();
    clockMs = 1501;
    Wire.connected = false;
    loop();
}
