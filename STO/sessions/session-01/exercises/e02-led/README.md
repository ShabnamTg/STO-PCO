# e02-led

**Exercise 1.2 · Protect an LED, read a divider**

**Goal.** Check the voltage drops around a red LED and its 330 Ω series resistor.

1. Unplug USB.
2. Wire the circuit as shown in the deck.
3. Run this starter using the [toolchain steps](../README.md).

   → Expect: GPIO23 stays HIGH and the LED glows steadily.

4. Measure the LED and resistor voltage drops using the probe positions on the exercise slide.

   → Expect: The drops add to the output voltage.

[PlatformIO settings](platformio.ini) · [C++ program](src/main.cpp) ·
[Arduino sketch](arduino/e02_led/e02_led.ino) · [Toolchain steps](../README.md)
