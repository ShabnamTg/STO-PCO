#include "../firmware/e05-adc/src/main.cpp"

#include <cassert>
#include <cstring>

int main(int argc, char** argv) {
    if (argc == 1) {
        setup();
        clockMs = 200;
        millivolts = 1100;
        loop();
        clockMs = 400;
        millivolts = 0;
        loop();
        assert(dacWrites == 0);
    } else {
        assert(idealDacMillivolts(0) == 0);
        assert(std::abs(idealDacMillivolts(128) - 1656.47f) < 0.01f);
        assert(idealDacMillivolts(255) == 3300);
        const bool selfTest = std::strcmp(argv[1], "adc") == 0;
        const uint32_t interval = selfTest ? 200 : 2000;
        constexpr unsigned expected[] = {
            0, 16, 32, 48, 64, 80, 96, 112, 128, 144, 160, 176, 192, 208, 224, 240, 255, 0,
        };
        unsigned index = 0;
        for (const unsigned code : expected) {
            const uint32_t reportTime = interval * (index + 1);
            clockMs = reportTime - 1;
            reportDacSweep(clockMs, selfTest);
            assert(dacWrites == index);
            clockMs = reportTime;
            millivolts = 1640;
            if (code == 0) {
                millivolts = 0;
            } else if (code == 255) {
                millivolts = 3100;
            }
            reportDacSweep(clockMs, selfTest);
            ++index;
            assert(dacWrites == index);
            assert(dacPin == 25 && dacValue == code);
            assert(clockMs == reportTime + (selfTest ? 20 : 0));
        }
    }
}
