#include "../firmware/e07-uart/src/main.cpp"

#include <cassert>
#include <string>

int main() {
    Sentence captured;
    for (const char ch : TEST_SENTENCE) {
        if (ch != '\0') {
            assert(captured.ingest(ch) == (ch == '\n'));
        }
    }
    assert(checksumOK(captured));
    assert(captured.size == strlen(TEST_SENTENCE));
    captured.text[8] = '9';
    assert(!checksumOK(captured));
    assert(!captured.ingest('$'));
    for (unsigned index = 0; index < sizeof(captured.text); ++index) {
        assert(!captured.ingest('x'));
    }
    assert(!captured.ingest('\n'));
    for (const char ch : TEST_SENTENCE) {
        if (ch != '\0') {
            captured.ingest(ch);
        }
    }
    assert(checksumOK(captured));
    showPosition(captured);
    constexpr char fixed[] = "$GPRMC,000000.00,A,4800.0000,N,01400.0000,E,0.0,0.0,010100,,,A*57\r\n";
    for (const char ch : fixed) {
        if (ch != '\0') {
            captured.ingest(ch);
        }
    }
    assert(checksumOK(captured));
    showPosition(captured);

    setup();
    Serial2.input = TEST_SENTENCE;
    clockMs = 1000;
    loop();

    Serial2.input = "$abc";
    clockMs = 2000;
    loop();

    std::string invalid = std::string("?") + TEST_SENTENCE;
    invalid[9] = '9';
    Serial2.input = invalid;
    clockMs = 3000;
    loop();

    const std::string overlong = "$" + std::string(83, 'x') + "\n?";
    Serial2.input = overlong;
    while (Serial2.available()) {
        loop();
    }
    clockMs = 4000;
    loop();
}
