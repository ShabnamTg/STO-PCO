# e06-i2c · Check the digital light reading

Use the GY-302 on GPIO21 and GPIO22 alongside the LDR on GPIO34. A valid zero has status `OK`.

- **[PlatformIO project](platformio.ini)** Open this folder in VS Code.
- **[Arduino sketch](arduino/e06_i2c/e06_i2c.ino)** Open this file in Arduino IDE.
- **[Session deck](../../session-02.pdf)** Find the wiring, predictions and step-by-step trials.

The core uses high-resolution mode and the default 500 ms interval.
Test a wrong address, then restore `ADDRESS = 0x23` and confirm fresh `OK` lux rows.
The instructor identifies any module that needs external pull-ups. You can measure them in the optional trial.
