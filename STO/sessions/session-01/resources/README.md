# Session 1 practical resources

**Goal.** Find the pins and open the same projects from a clone or the ZIP.

1. Open the [board photo and pinout](board-photo-and-pinout/README.md) to find labelled pins before wiring.
2. Extract the [code ZIP](session-01-code.zip) if you need the download route.
3. Open its `session-01/` folder.

   → Expect: `exercises/` and `resources/` sit beside one another, as in a clone.

## Plot the capacitor response

**Goal.** Plot both phases from the measurements you recorded in Exercise 1.3.

1. Keep the [original serial capture](../setup.md#save-output-you-can-evaluate).
2. Enter `exercises/e03-rc` in your clone or extracted ZIP.
3. Substitute the full capture path for `PATH_TO_LOG`, keeping the quotes.
4. Run the [plot script](plot-rc.py) for your OS.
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

5. Use the [illustrative CSV](rc-example.csv) at `../../resources/rc-example.csv` as the capture path for practice.
6. Copy your experiment’s CSV and SVG to your local notebook folder.
7. Collect your own data for the [assignment](../assignments/assignment-1.3/README.md).
