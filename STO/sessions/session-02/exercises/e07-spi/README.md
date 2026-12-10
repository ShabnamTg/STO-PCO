# e07-spi · Read the course tag

Power the RC522 at 3.3 V. Its SDA header is CS in SPI mode. Both IDEs use MFRC522 1.4.12.

- **[PlatformIO project](platformio.ini)** Open this folder in VS Code.
- **[Arduino sketch](arduino/e07_spi/e07_spi.ino)** Open this file in Arduino IDE.
- **[Exercise 2.3](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=spi-wiring)** Find the wiring, predictions and step-by-step trials.
- **[Arduino library setup](../../setup.md#install-the-arduino-reader-library)** Install the pinned library before Verify.

The core uses the wired default select GPIO5. Expect a reader version and a UID when you present the course tag.
