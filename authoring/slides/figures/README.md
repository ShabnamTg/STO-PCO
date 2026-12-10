# Shared circuit and signal figures

**[USB-C board references](../../../STO/sessions/session-01/resources/board-photo-and-pinout/README.md)** — Find the
AZ-Delivery photograph, manufacturer pinout, and their provenance for the
[Session 1 deck](../README.md#first-session).

These editable LaTeX sources belong to the experiments and are reused by the
Session 1 teaching blocks. The slide build runs from `authoring/slides`
and inputs them explicitly. CircuitikZ supplies the symbols; the existing fh-ooe
style supplies the relevant packages.

- **[Spacing inventory and review](spacing-inventory.md)** — Check placements across the theory and workshop circuits.
- **[Schematic rules](../../../AGENTS.md)** — Apply the numeric spacing rules before changing a figure. Review both the rendered output and the LaTeX geometry.

The document passes `european,RPvoltages` to CircuitikZ before loading the fh-ooe
class. This is the single global configuration for European component defaults;
do not add per-figure American/European overrides. Use the explicit `battery1`
component for the DC sources shown here: the European option does not itself
replace every voltage source with a battery. The Schmitt buffer uses a rectangular
symbol with hysteresis marking.

Voltage arrows have one head and point from the positive terminal toward the
negative terminal. On the LED voltage-loop figure, the source arrow and both load
arrows point downward. A distinct dashed clockwise traversal goes upward through
the source and downward through the loads. Thus the potential changes are
`+UGPIO - UR - ULED = 0`. Source symbols model the stated DC voltage and do not
require a battery where the experiment actually uses a GPIO or laboratory supply.

Every MCU-facing drawing identifies the ESP32 signal and GND terminals.
Conceptual lecture circuits use reference-ground symbols. Complete student wiring
circuits draw actual returns to board GND and omit redundant ground glyphs. The divider names Uin/Uout;
the RC and filtered-button drawings name US/UC; the raw-button drawing names
US/Uin and RP/S1. These names agree with the adjacent equations. Initial value
U0 = UC(0) is a state of UC, not another source or component.
The generic current-law figure is explicitly a loaded-divider model rather than
an incomplete ESP32 wiring diagram. The whole-deck agreement audit is recorded
in the [review inventory](spacing-inventory.md).

- `workshop-circuits.tex`: complete board-specific physical circuits, including
  upright voltmeter and all buffer power/bypass connections.
- `led-voltage-loop.tex`: the GPIO-driven LED circuit as a closed voltage loop.
  The source is enclosed in a labelled simplified ESP32 HIGH-state output model.
  Its GPIO/GND terminals connect to the external R/LED branch; this does not
  prescribe an external battery.
- `divider-branch-currents.tex`: current balance at a loaded divider junction.
- `rc-changeover-switch.tex`: the actual switch selects supply or ground through R.
- `button-rc-schmitt.tex`: RC filtering followed by a noninverting Schmitt buffer.
- `debounce-model.dat`: ideal illustrative contact/RC/Schmitt signals, not measurements.

## Debounce trace definition

The data samples an analytical piecewise RC model every 0.05 ms, from 0 to 15 ms.
The contact opens/closes at 2.0, 2.2, 2.4, 2.6, and 2.8 ms, then stays closed.
Contact 1 means open, 0 means closed. Supply is 3.3 V, RP is 10 kilohm, RS is
1 kilohm, and C is 1 microfarad. Initially the capacitor is charged to 3.3 V.

For each constant-contact interval, advance voltage by
`U_next = U_final + (U - U_final) * exp(-dt/tau)`.
Open: U_final = 3.3 V and tau = RP*C = 10 ms.
Closed: U_final = 3.3*RS/(RP+RS) = 0.3 V and
tau = RP*RS/(RP+RS)*C = approximately 0.909 ms.

The illustrative noninverting Schmitt output starts high, changes low at 1 V,
and changes high at 2 V. These thresholds explain hysteresis; they are not
specifications for an ESP32 input or an unselected buffer. Use the actual part's
documented thresholds and tolerances for hardware validation.

This model illustrates one bounce pattern. It does not establish that the chosen
RC values suppress every possible bounce or satisfy a particular device's timing.

## Session 1 standalone figures

- **[divider-adc-model](divider-adc-model.tex)** — R1/R2 spacing, tap and paired ADC/GND terminals.
- **[pullup-model](pullup-model.tex)** — Pull-up, switch, source and GPIO return.
- **[e01-gpio-timing](e01-gpio-timing.tex)** — Aligned ideal GPIO2 levels and intervals.
- **[contact-bounce](contact-bounce.tex)** — Illustrative S1 contact on a millisecond axis.
- **[acceptance-timing](acceptance-timing.tex)** — Raw candidate and accepted levels on a shared clock.
- **[debounce-signals](debounce-signals.tex)** — Contact, capacitor and GPIO33, with illustrative thresholds.
- **[breadboard-strips](breadboard-strips.tex)** — Continuity within two five-hole strips.
- **[block-map](block-map.tex)** — Four independent blocks and GPIO names.
- **[build-flow](build-flow.tex)** — USB upload and serial return path.
- **[led-iu-sketch](led-iu-sketch.tex)** — Illustrative LED voltage/current working point.
- **[rc-sampling](rc-sampling.tex)** — Calculated capacitor samples and ADC limits.
- **[rc-tau-compare](rc-tau-compare.tex)** — Calculated crossings of the 63% level.
- **[led-voltage-example](led-voltage-example.tex)** — Worked 330 Ω LED loop with the output-model enclosure and shared voltage symbols.
- **[rc-threshold-crossing](rc-threshold-crossing.tex)** — Calculated fall toward a final level, with the threshold and crossing time marked.
- **[rc-crossing-example](rc-crossing-example.tex)** — Charge samples and an interpolated crossing from the shipped example CSV.
- **[session-01-breadboards](session-01-breadboards.tex)** — Bench and exercise views with row, rail, pin and polarity labels.

## Session 2 interface profiles

| Figure in session-02-theory.tex | Topic | Diagram |
| --- | --- | --- |
| ADCSamples | ADC | Analogue input and return with a model waveform and marked sample instants |
| IICProfileBus | I2C | Shared SDA and SCL, one pair of pull-ups, two BH1750 addresses and the SSD1306 address |
| IICEquivalent | I2C | The same SDA line with one output closed and both outputs open, with receivers inside the two device boxes and shared capacitance outside |
| SPIProfileBus | SPI | Shared clock and data, three distinct selects, unselected MISO outputs released |
| UARTDuplexLink | UART | Crossed TX/RX between an ESP32 and one peer, with common GND |
| UARTSenderLink | UART | GPS TX to ESP32 RX, with common GND and the ESP32 TX unused |

The profile drawings label signals. The comparison headings link to them.
The Session 2 pin table and exercises show the GPIO mapping and fixture wiring.

The museum's conflicting MISO drivers (p. 22) and the buoy's unreadable
characters (p. 27) use separate illustrative symptom figures, SPIStory and
UARTStory.

## Session 2 protocol timing

| Drawing | Slide | Signal and timing model |
| --- | ---: | --- |
| IICTransaction | 18 | Aligned SCL and SDA for a two-byte BH1750 read. Shows every bit, START, address ACK, controller ACK and NACK, and STOP. |
| SPITiming | 24 | Aligned CS, SCK, MOSI and MISO with one byte in each direction and rising-edge samples. |
| UARTTiming | 29 | The first NMEA character at ESP32 RX, with start and stop levels, LSB-first data and sample centres. |

All three traces represent illustrative logic levels on explicit time axes.
