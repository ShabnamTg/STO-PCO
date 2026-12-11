# Session 2 · Resources

- **[Board photo and AZ-Delivery pinout](../../session-01/resources/board-photo-and-pinout/README.md)** Match the pin labels to your USB-C board before wiring.
- **[All four starters and plot files](session-02-code.zip)** Download projects for either IDE in one archive.
- **[Plot script](plot-light.py)** Compare two ADC light-step runs with the standard Python 3 library.
- **[Example CSV](light-example.csv)** Try the script on illustrative data.
- **[Revisit the voltage divider](../../../virtual-labs/README.md#voltage-dividers)** Keep the supply and R₂ fixed and increase R₁. Watch the middle-node voltage, then predict what your ADC will read as the upper LDR resistance increases.

## Plot a light step

**Goal.** Compare voltage over time for one sample and a 16-sample window.

1. Capture both light steps as in the [serial workflow](../../session-01/setup.md#save-output-you-can-evaluate).
2. Name the local captures `window-1.csv` and `window-16.csv`.
3. Open a terminal in the `e05-adc` project folder.
4. Run the plot command for your OS.
   - a. **Windows.**

     ~~~sh
     py ../../resources/plot-light.py ../../notebook/window-1.csv ../../notebook/window-16.csv ../../notebook/response.svg
     ~~~

     → Expect: The SVG is saved in the notebook.

   - b. **macOS or Linux.**

     ~~~sh
     python3 ../../resources/plot-light.py ../../notebook/window-1.csv ../../notebook/window-16.csv ../../notebook/response.svg
     ~~~

     → Expect: The SVG is saved in the notebook.

5. Open the SVG in your browser.
6. Check the labels for time, sampled voltage and rolling mean.

   ✗ If not: Check that the captures retain the `ms,counts,mV,mean_mV` header and at least two valid sample rows each.

## Try the illustrative CSV

**Goal.** Check that plotting works from a clone or an extracted ZIP.

1. Open a terminal in `exercises/e05-adc`.
2. Run the example for your OS.
   - a. **Windows.**

     ~~~sh
     py ../../resources/plot-light.py ../../resources/light-example.csv response.svg
     ~~~

     → Expect: The project folder contains an SVG.

   - b. **macOS or Linux.**

     ~~~sh
     python3 ../../resources/plot-light.py ../../resources/light-example.csv response.svg
     ~~~

     → Expect: The project folder contains an SVG.
