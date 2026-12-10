# Electricity through water

Open [hydraulic-electronics-lab.html](hydraulic-electronics-lab.html) from your local clone in a browser. On GitHub, open the file link, choose **Download raw file**, then open the downloaded HTML. The lab works offline.

Start with **How to read the models**. Colour shows pressure relative to a reference, just as electric potential is measured relative to ground. Moving tracers show flow, the analogue of current. Use the experiment menu to jump to a circuit.

## Voltage dividers

Choose **A2 · Kirchhoff’s loop rule**. At the default settings the pump supplies 9 V and the middle node reads 6 V. Predict the middle-node voltage if you increase R₁ from 2 Ω to 4 Ω while keeping R₂ at 4 Ω. Move the R₁ slider, then check the gauge and the two voltage drops.

In the Session 2 light divider, the LDR takes the place of R₁. Use what you saw in the model to predict how covering the LDR changes the voltage at the ESP32 ADC input.

## Capacitor charging

Choose **B1 · Capacitor: charging and discharging**. Use **Defaults**, then **Charge** and **Empty** to watch the voltage rise from zero. At R = 1 kΩ and C = 1 mF, one time constant is 1 s. Find where the voltage reaches about 63% of its final value on the oscilloscope.

Predict when the curve will reach the same voltage with R = 2 kΩ. Change the resistance, press **Empty** and compare the two rise times. Press **Discharge** to see the current reverse. In Session 1, use the R and C from your own circuit when comparing the shape with your ESP32 capture.

The simulation is by Volker Christian and is distributed under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/).
