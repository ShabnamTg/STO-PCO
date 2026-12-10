# e05-adc · Measure light and test the DAC

Use GPIO34 for the tap, then compare the range, the rolling mean and the two-point index.

- **[PlatformIO project](platformio.ini)** Open this folder in VS Code.
- **[Arduino sketch](arduino/e05_adc/e05_adc.ino)** Open this file in Arduino IDE.
- **[Session deck](../../session-02.pdf)** Find the wiring, predictions and step-by-step trials.

The core ends with the original sampling window of 1 and your measured supply and calibration points. Expect `OK` for a tap within the accepted range. Compare windows in the optional trial.

For the LED trial use the new fixed 1 kΩ resistor and the red LED from Session 1.
Set `DAC_MODE` to `DacMode::LED_SWEEP`. `DAC_STEP` defaults to 16 codes and the
interval is 2 s. Set `DAC_HOLD_CODE` to a code from 0 to 255 for a meter reading
at a fixed level or leave it at `-1` to sweep. The LED output log contains the
code and model voltage in millivolts.

`DacMode::ADC_SELFTEST` measures the DAC through GPIO34 and compares the ADC
reading with the ideal voltage. Follow the deck to isolate the divider
before making the bridge. Return `DAC_MODE` to `DacMode::OFF` after either trial.
