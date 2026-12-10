# e04-level

**Exercise 1.4 · Count every press once**

**Goal.** Give a floating GPIO32 input a defined level.

1. Compare a floating input with the external 10 kΩ pull-up as in the exercise.
2. Compare it with the internal pull-up.

   → Expect: 1 when the referenced button is released and 0 when pressed.

[PlatformIO settings](platformio.ini) · [C++ program](src/main.cpp) ·
[Arduino sketch](arduino/e04_level/e04_level.ino) · [Toolchain steps](../README.md)
