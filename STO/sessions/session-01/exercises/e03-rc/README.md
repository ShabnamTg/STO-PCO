# e03-rc

**Exercise 1.3 · Record and read a charging curve**

**Goal.** Record charge and discharge through 10 kΩ for a 100 µF capacitor read at GPIO34.

1. Run this starter using the [toolchain steps](../README.md).

   → Expect: Serial phase, elapsed time and voltage every 20 ms.

[PlatformIO settings](platformio.ini) · [C++ program](src/main.cpp) ·
[Arduino sketch](arduino/e03_rc/e03_rc.ino) · [Toolchain steps](../README.md)

## Plot your capture

**Goal.** See both phases in a plot of your original readings.

1. Save the original capture: use the PlatformIO file under `logs/` or copy Arduino Serial Monitor output to plain text.
2. Enter `exercises/e03-rc` in your clone or extracted ZIP.
3. Substitute the full capture path for `PATH_TO_LOG`, keeping the quotes.
4. Run the plot command for your OS.
   - a. **Windows.** Run:

     ~~~powershell
     py ../../resources/plot-rc.py "PATH_TO_LOG" rc-10k.svg
     ~~~

     → Expect: `rc-10k.svg` in the project folder.

   - b. **macOS.** Run:

     ~~~sh
     python3 ../../resources/plot-rc.py "PATH_TO_LOG" rc-10k.svg
     ~~~

     → Expect: `rc-10k.svg` in the project folder.

   - c. **Linux.** Run:

     ~~~sh
     python3 ../../resources/plot-rc.py "PATH_TO_LOG" rc-10k.svg
     ~~~

     → Expect: `rc-10k.svg` in the project folder.

5. Use [the illustrative CSV](../../resources/rc-example.csv) at `../../resources/rc-example.csv` in place of your capture path to practise.
