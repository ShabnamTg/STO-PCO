# e04-edges

**Exercise 1.4 · Count every press once**

**Goal.** Capture falling edges at GPIO32 in microseconds with the external pull-up.

1. Send `a` in Monitor.

   → Expect: The armed message.

2. Press and release ten times.
3. Send `d`.

   → Expect: The edge count and timestamp dump.

4. Check for bounce.

[PlatformIO settings](platformio.ini) · [C++ program](src/main.cpp) ·
[Arduino sketch](arduino/e04_edges/e04_edges.ino) · [Toolchain steps](../README.md)
