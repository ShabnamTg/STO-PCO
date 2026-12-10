# Session 1 notebook

**Goal.** Keep an ungraded record of your predictions and bench results.

1. Save this file as `STO/sessions/session-01/notebook/README.md` on your computer.
2. Keep your notes and raw captures there; Git ignores the folder, so never use `git add -f` on notebook files.
3. Record the date and pair number P.
4. Record the course firmware commit or release.
5. Record the board, port, IDE/platform version and serial speed.
6. Record builder and coder as partner A/B.
7. Enter predictions before the trial.
8. Record actual observations with units.
9. Mark each trial Pass, Fail or Pending.
10. Explain any missing run.

| Exercise | Builder | Coder | Starter and local settings changed |
| --- | --- | --- | --- |
| Exercise 1.1 | | | e01-blink |
| Exercise 1.2 | | | e02-led, e02-divider |
| Exercise 1.3 | | | e03-rc |
| Exercise 1.4 | | | e04-level, e04-edges, e04-debounce |

## Exercise 1.1 · Prove which firmware runs

| Trial | Predicted pulses per group and period, or serial symptom | Observed pulses and period, or serial symptom | ON / short OFF / long dark intervals (ms) and exact banner | Result |
| --- | --- | --- | --- | --- |
| VERSION = 1 | | | | |
| VERSION = 3 | | | | |
| Monitor at 9600 baud, then restored to 115200 | | | | |

**Goal.** Distinguish the final short OFF interval and group pause that make up the long dark interval.

1. Use consecutive timestamps to compare the intervals.
2. Record the board, port, Build and Upload results and the GPIO you used.
3. Record why and how you wired the GPIO23 fallback if you used it.
4. Explain what changed when you broke and repaired the serial link.

## Exercise 1.2 · Protect an LED, read a divider

| GPIO23 steady HIGH | Predicted current (mA) | U_GPIO (V) | U_R (V) | U_LED (V) | U_R / 330 Ω (mA) | Loop residual (V) | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 330 Ω, red LED | | | | | | | |

| R1 / R2 | REPORT_MS | Actual supply (V) | Predicted tap (V) | Meter (mV) | ADC (mV) | ADC minus meter (mV) | Observed interval (ms) | Result |
| --- | ---: | --- | --- | --- | --- | --- | --- | --- |
| 10 kΩ / 10 kΩ | 500 | | | | | | | |
| 10 kΩ / 10 kΩ | 100 | | | | | | | |
| 10 kΩ / 22 kΩ | 100 | | | | | | | |

**Goal.** Separate the effects of timing and hardware changes.

1. Record which change affected timing.
2. Record which change affected voltage.

## Exercise 1.3 · Record and read a charging curve

| R, C = 100 µF | SAMPLE_MS / PHASE_MS | Predicted τ (s) | GPIO18 HIGH (V) | Samples bracketing 63.2% of the step (ms, mV) | Estimated τ (s) | Clipping or other limitation | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10 kΩ | 20 / 6000 | | | | | | |
| 10 kΩ | 200 / 6000 | | | | | | |
| 22 kΩ | 20 / 12000 | | | | | | |

1. Keep `rc-10k.csv`, `rc-10k.svg`, `rc-22k.csv` and `rc-22k.svg` beside this notebook.
2. Explain the effect of sampling interval versus resistance:

## Exercise 1.4 · Count every press once

| Input mode | Prediction | Released level | Pressed level | Result |
| --- | --- | --- | --- | --- |
| Floating | | | | |
| External 10 kΩ | | | | |
| Internal pull-up | | | | |

| Raw GPIO32 capture | Physical presses | Predicted edges | Actual falling edges | Overflow flag | Result |
| --- | ---: | --- | --- | --- | --- |
| External pull-up, arm then dump | 10 | | | | |

1. Keep `edges.txt` beside this notebook.
2. Identify a group of closely spaced timestamps if present.

| STABLE_MS / BLOCKING_LED | Prediction | Presses attempted / accepted | Short taps, latency and heartbeat | Result |
| --- | --- | --- | --- | --- |
| 20 / false | | | | |
| 2 / false | | | | |
| 200 / false | | | | |
| 20 / true | | | | |
| Restored 20 / false | | | | |

1. Explain one difference between raw edges, accepted presses and missed taps:

## Live check

| Partner | Board/port, build and upload | Predicted change and observed result | Live check status |
| --- | --- | --- | --- |
| A | | | |
| B | | | |

Fault investigated, recovery and remaining pending work:

## Assignment notes

**Goal.** Turn your local notes into evidence that another person can check.

1. Fill in your settings, predictions, measurements and explanations.
2. Include units.
3. Cite the relevant log lines.
4. Copy the required logs, plots, values and text into `STO/sessions/session-01/assignments/assignment-1.y/p<PP>/`; upload no personal data (GDPR/DSG).
5. Follow the [submission checklist](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/assignments/README.md).

### Assignment 1.1 · Give your program its own signature

- Pair number, VERSION, PULSE_MS, PAUSE_MS and exact start message:
- Predicted period and calculation:
- Four or more group-start timestamps and the periods between them:
- Predicted vs. measured period and deviation (ms):
- What the pattern proves compared with a steady light (two sentences):

### Assignment 1.2 · Swap the divider and check the energy budget

- Pair number, REPORT_MS and measured 3V3:
- Tap prediction using the measured supply, observed log intervals and explanation of the ADC–meter difference:

| Divider | Predicted | Meter | ADC |
| --- | --- | --- | --- |
| Tap voltage (V or mV) | | | |

| LED loop | Predicted | Meter or derived from meter | ADC (mark if unused) |
| --- | --- | --- | --- |
| GPIO output (V) | | | |
| Resistor voltage (V) | | | |
| LED voltage (V) | | | |
| LED current (mA) | | | |
| Resistor power (mW) | | | |

- LED loop residual (V) and interpretation:

### Assignment 1.3 · Predict and measure your own time constant

- Pair number, resistor arrangement, effective resistance and capacitance:
- Predicted time constant, SAMPLE_MS and PHASE_MS with justification:
- Measured 3V3 rail voltage used for the HIGH drive, 63.2% crossing target and bracketing sample times and voltages:
- Interpolated time, calculated time constant and percentage deviation:
- Clipped samples, impact of part tolerance and impact of sample spacing:

### Assignment 1.4 · Build a counter you can trust

- Pair number, alive interval and predicted count for ten presses:
- Edge count, overflow flag and timestamps showing bounce:
- Accepted count, LED behaviour and observed alive intervals while pressing:

| Problem | Your hardware or software fix and why it works |
| --- | --- |
| Ghost presses | |
| Double counts | |
| Misses | |
