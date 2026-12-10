# e01-blink

**Exercise 1.1 · Prove which firmware runs**

**Goal.** Identify the running program using its startup message and on-board GPIO2 LED.

1. Open this starter using the [toolchain steps](../README.md).
2. Watch the LED after the version 1 banner.

   → Expect: One short flash per group.

   ✗ If not: If the banner is correct but the LED stays dark:
   - a. Unplug USB.
   - b. Follow the GPIO23 fallback on the exercise slide using the external LED and 330 Ω resistor.

[PlatformIO settings](platformio.ini) · [C++ program](src/main.cpp) ·
[Arduino sketch](arduino/e01_blink/e01_blink.ino) · [Toolchain steps](../README.md)
