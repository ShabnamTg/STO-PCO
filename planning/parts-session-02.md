# Session 2 parts and stock check

The order-derived inventory and BOJACK assortment screenshot are starting points
for a physical count. Let Q be the number of pairs. Order only the shortfall after
checking actual stock, markings and variants.

| Item | Prepare | Inventory or action |
| --- | ---: | --- |
| AZ-Delivery ESP32 Dev Kit C USB-C | Q | Reuse the Session 1 boards. Inventory 146 lists 15. |
| Breadboard, USB data cable, meter with probes | Q each | Reuse the Session 1 kit. Check data and continuity. |
| 5516 LDR | Q | Inventory 044 lists five. Order matching devices for the shortfall. |
| 10 kΩ breadboard trimmer | Q | Check assortment 179. |
| 10 kΩ resistor | 1 per pair | Reuse one from the Session 1 kit. |
| Fixed 1 kΩ resistor | Q | Add one to each take-home kit for LED loading. Reuse the Session 1 red LED. |
| 100 nF ceramic capacitor | Q | Check assortments 177/178. Connect from the ADC node to ground. |
| GY-302/BH1750 | Q | Inventory 031 lists ten. Check ADDR, headers and the pull-up supply rail. Verify the resistance-check route on the issued module. |
| 4.7 kΩ resistor | 2 per board without pull-ups | Count spares from the resistor assortments. |
| RC522 with course tag or fob | Q | Check inventories 081/082 and verify the tag with the module. |
| GT-U7 GPS and matching antenna | Q each | Verify the issued breakout operates on 3V3 with its antenna. Confirm TXD is 3.3 V logic before connecting GPIO26. |
| M–F jumpers | 12 per pair | Reuse and top up the Session 1 kit. Reuse 2 for GT-U7 VCC to the positive 3V3 rail and GND to the negative rail. |
| F–F jumpers | 5 per pair | Use all 5 for SPI and reuse 1 for GT-U7 TXD to GPIO26. |
| M–M jumpers | 10 per pair | Reuse and top up the Session 1 kit. |
| Two-channel oscilloscope with passive probes | 1 shared station | Prepare I2C rise time, SPI CS/SCK and UART timing views. |

If matching 5516s arrive late, issue identifiable 5506 or 5528 devices from the
mixed kit. Keep the 10 kΩ resistor and measure the covered and lit points for each
fixture. Confirm both points can be brought inside the ADC exercise range.
Pairs take the kit home for the assignments. The oscilloscope stays in class.
