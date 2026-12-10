# e07-uart · Check GPS or loopback sentences

Use GPIO26 as the receiver. Power the issued GT-U7 from the 3V3 positive rail with M–F, connect ground to the negative rail with M–F and TXD to GPIO26 with F–F. TXD is a 3.3 V logic signal (checked by the instructor). The optional local position display is for a separate GPS run. Capture assignment logs with `SHOW_POSITION = false`.

- **[PlatformIO project](platformio.ini)** Open this folder in VS Code.
- **[Arduino sketch](arduino/e07_uart/e07_uart.ino)** Open this file in Arduino IDE.
- **[Exercise 2.4](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=loopback)** Find the wiring, predictions and step-by-step trials.

End the core at `RX_BAUD = 9600` with `SHOW_POSITION = false` and a fresh `CHECKSUM_OK`. Use `LOOPBACK = false` with the GPS or `true` for the one-board fallback.

The wiring slide shows both sources. Keep the RC522 connected if it is fitted.
