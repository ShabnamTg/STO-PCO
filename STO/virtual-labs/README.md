# Electricity through water

**[Open the interactive lab](https://rawcdn.githack.com/VOC-FH/STO-PCO/e8638c81e4674cee85d43366b451da4248ec7e60/STO/virtual-labs/hydraulic-electronics-lab.html)** in your browser. If rawgit.hack shows its external content notice, choose **Open the page**.

For offline use, open `STO/virtual-labs/hydraulic-electronics-lab.html` in your local clone.

Start with **How to read the models**. Colour shows pressure relative to a reference, just as electric potential is measured relative to ground. Moving tracers show flow, the analogue of current. Use the experiment menu to jump to a circuit.

## Voltage dividers

**[Open A2 · Kirchhoff’s loop rule](https://rawcdn.githack.com/VOC-FH/STO-PCO/e8638c81e4674cee85d43366b451da4248ec7e60/STO/virtual-labs/hydraulic-electronics-lab.html#kvl)** to explore the voltage divider. At the default settings the pump supplies 9 V and the middle node reads 6 V. Predict the middle-node voltage if you increase R₁ from 2 Ω to 4 Ω while keeping R₂ at 4 Ω. Move the R₁ slider, then check the gauge and the two voltage drops.

In the Session 2 light divider, the LDR takes the place of R₁. Use what you saw in the model to predict how covering the LDR changes the voltage at the ESP32 ADC input.

## Capacitor charging

**[Open B1 · Capacitor charging and discharging](https://rawcdn.githack.com/VOC-FH/STO-PCO/e8638c81e4674cee85d43366b451da4248ec7e60/STO/virtual-labs/hydraulic-electronics-lab.html#rc)** to explore the time constant. Use **Defaults**, then **Charge** and **Empty** to watch the voltage rise from zero. At R = 1 kΩ and C = 1 mF, one time constant is 1 s. Find where the voltage reaches about 63% of its final value on the oscilloscope.

Predict when the curve will reach the same voltage with R = 2 kΩ. Change the resistance, press **Empty** and compare the two rise times. Press **Discharge** to see the current reverse. In Session 1, use the R and C from your own circuit when comparing the shape with your ESP32 capture.

The simulation is by Volker Christian and is distributed under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/).
