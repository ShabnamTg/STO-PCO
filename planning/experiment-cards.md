# Experiment cards

Each planned card specifies an independent starting point.
Session timings are authoritative in [the STO schedule](special-topics.md).
See [session 1](../STO/sessions/session-01/README.md) for the GitHub download route and actual files.

The [first-session guide](../authoring/session-01/instructor-guide.md) and detailed E01-E04
entry pages expand these cards for Tuesday, 1 December 2026. The cards retain
course-wide summaries; the Session 1 deck owns the first-session practical steps.

For each card, students record the circuit or message path, their purposeful
change, measured/observed evidence, and an explanation. Rotate practical roles.
Use the selected board's actual pinout, electrical limits, and available peripherals.

The ESP32 is the central instrument and controller. Every electronics concept
connects to an MCU code task. Students make a purposeful change in every experiment,
then compare physical or measured behaviour with their prediction. Each independent
starter must expose a small relevant parameter or application behaviour to change.

## E01 - Flash, change, observe

- Start: selected board, LED and compiled serial example with upload instructions.
- Do: identify power, ground, chosen GPIO, and USB/serial connection; flash the
  example; change one timing value and one serial message.
- Observe: correlate code changes, visible output, and timestamps.
- Investigate: incorrect serial settings or selected port; restore the connection.
- Keep: board identification, changed value, and evidence that the intended firmware runs.

## E02 - Calculate and measure simple circuits

- Start: low-voltage supply, LED, resistors, breadboard, and multimeter.
- Recap: U = RI; current balance at a junction; voltage balance around a loop;
  divider output Uout = Uin * R2 / (R1 + R2).
- Do: choose an LED resistor from supplied LED data and target current; drive the
  LED from ESP32 code. Read a divider with the ADC, modify the report interval,
  and compare MCU observations with meter measurements and calculated values.
- Investigate: a documented resistor-value mismatch; compare predicted and measured values.
- Keep: circuit sketch, calculations with units, code change, measured/printed
  values, and compatibility decision.

## E03 - Observe a capacitor charging and discharging

- Start: prepared RC circuit and high-impedance voltage acquisition example.
  Choose R and C for a time constant visible over seconds; verify the circuit first.
- Recap: tau = RC; charging Uc(t) = Us * (1 - exp(-t/tau)); discharging
  Uc(t) = U0 * exp(-t/tau). About 63% of the charging step occurs after one tau.
- Do: charge and discharge through the specified resistance; use ESP32 code to
  record timestamped voltage samples; change the sampling interval and compare;
  change R or C, predict the physical effect, and repeat.
- Investigate: explain the consequence of sampling too slowly using a supplied trace.
- Keep: two labelled curves and a physical explanation of response time and filtering.
  The charging equation is derived from a first-order differential equation; students use, not solve, it. Discharge through the resistor.

## E04 - Inputs and responsive timed behaviour

- Start: button and LED example with serial timing observations and two timing variants.
- Do: inspect pull-up behaviour and button bounce; compare polling with a supplied
  interrupt example; replace a blocking LED delay with the supplied timed approach.
- Observe: button response while a separate periodic task continues.
- Compare: raw contact events, a prepared RC/Schmitt input, and nonblocking
  software acceptance. Relate capacitor voltage and hysteresis to GPIO event counts.
- Investigate: measure how blocking work changes response time; explain why the
  timing design must accommodate multiple activities.
- Keep: input/output trace and an explanation of bounce handling and responsiveness.

## E05 - Convert voltage and code with ADC and DAC

- Start: 10 kΩ trimmer, 5516 LDR or 5506/5528 fallback, 10 kΩ 1% resistor,
  100 nF, meter and independent GPIO34 acquisition starter.
- Do: compare counts and calibrated millivolts with the meter at three positions.
  Compute divider resistance using measured supply. Set covered and lamp references.
- Vary: compare WINDOW 1 and 16 at the same sample spacing.
- Investigate: open the tap jumper while leaving the fixed resistor on the ADC
  side to pull the input low. Retain the invalid status. Plot a light step optionally.
- Optional in class: sweep a red LED through a fixed 1 kΩ resistor and test
  the ADC with its own DAC stimulus. Reuse the Session 1 LED.
- At home: record the LED threshold, measure open and loaded voltage at the
  assigned code and estimate output resistance from the series-resistor drop.

## E06 - Find and read an I2C sensor

- Start: GY-302/BH1750 at SDA21/SCL22, ADDR low, and the independent dual-reading
  starter. Add two 4.7 kΩ pull-ups only if the module lacks its own.
- Do: check idle levels, scan, read lux, change resolution and report interval,
  and compare lux with the LDR index at three light levels.
- Investigate: request 0x5C with ADDR low and distinguish NACK from valid darkness.
  Open SDA and diagnose bus loss. Use the shared scope optionally to check rise time.

## E07a - Select an SPI badge reader

- Start: 3.3 V RC522 and course tag or fob. The e07-spi starter pins MFRC522 1.4.12.
- Do: read VersionReg before presenting the tag, then capture its UID.
- Investigate: change CS to test loss of selection and restore it. The
  instructor can demonstrate two readers and check CS and SCK at the shared scope.
- Keep: original version and UID log, and why SPI selects by CS while I2C selects by address.

## E07b - Receive and check a UART stream

- Start: GT-U7 with antenna on the same ESP32 or GPIO25-to-GPIO26 loopback.
  The independent e07-uart starter works with the RC522 still connected.
- Do: inspect checksum outcomes at 9600 Bd, 8N1. Change receive baud and restore it.
- Investigate: position locally, staleness with TXD disconnected, or bit
  timing on the shared scope.
- Keep: correct and wrong-baud captures, observed sentence time, and checksum
  and junk counts. Both E07a and E07b use only the take-home kit for graded work.

## E08 - Trace a local network exchange

- Start: laboratory router and two prepared ESP32/host UDP/TCP examples with capture support.
- Do: modify the ESP32 payload or send interval; record device address, subnet, gateway, DNS, destination, and port; exchange
  a datagram and a length-delimited message over a TCP stream; inspect the capture.
- Investigate: wrong destination port or unresolved host name; locate the failed boundary.
- Keep: labelled path and an explanation that TCP does not preserve application
  message boundaries. Students need not build a framing implementation in this unit.

## E09 - Modify a small HTTP service

- Start: built SNode.C service with one route, JSON handling, request logging,
  command-line client instructions, and an ESP32 HTTP client example.
- Do: inspect a request/response; change one route's application behaviour; submit
  a physical reading; observe status and response body.
- Investigate: request an unknown route or submit malformed data; explain the response.
- Discuss: a prepared blocking-handler trace shows how other requests are delayed.
- Keep: inspected exchange and explanation of the service's event-driven responsibility.

## E10 - A live reading and the history behind it

A room reading stays green after the sensor goes quiet. How can the browser tell when it last heard **from the device**?

- **Prepared starting point (planned).** An ESP32 ADC/HTTP project, a local SNode.C service with storage and a prewired browser page. Start them with an empty live stream and a few explicitly labelled historical fixture rows. Each record carries device ID, sequence, value, unit, UTC sample time and receipt time. The lab clock baseline and freshness limit are supplied. Read, persist and fan out each accepted observation once. Later MQTT ingestion uses this same path.
- **Trace one sample.** Predict what periodic HTTP polling would do while the sensor is quiet. Turn the potentiometer; inspect the ESP32 POST and the service-assigned observation ID. The browser opens `new EventSource("/events")`. In a `text/event-stream` response, find `id: 42`, `event: measurement` and a `data:` line containing the JSON record, followed by a blank line. Follow the named event into `addEventListener("measurement", ...)` and match its ID, units and displayed value.
- **Change and interrupt.** Change the firmware report period from 2 to 5 s and compare timestamps over three arrivals. Interrupt the browser stream, pause reports and restore only the browser connection. Watch connection status recover while the sample ages beyond the supplied 12 s limit. Resume reporting, turn the knob and identify the observation that clears the stale flag.
- **Keep.** Query `GET /history?device=bench-1&limit=5` over ordinary HTTP. Match the ID across history and the live event. Save one stale screenshot with its sample time and a short explanation of why opening a stream cannot make the sensor reading fresh.

## E11 - Publish to independent subscribers

- Start: prepared broker, clients, credentials, and ESP32 publishing example.
- Do: observe a physical reading using two independent subscribers; change the
  publication topic in ESP32 code, then adapt the topic filter and try
  single-level/multi-level wildcards.
- Investigate: a filter that matches no publication; use broker/client observations
  to distinguish a topic mismatch from missing connectivity.
- Keep: topic/payload example, units and identity, and explanation of broker routing.

## E12 - Delivery, retained data, and actual state

- Start: commandable LED node with separate request and reported-state topics,
  retained observation, Last Will, and controlled disconnect/fault instructions.
- Do: observe a retained message on subscribing; command the LED and verify its
  reported physical state; change the node's reported-state timing in code;
  interrupt the connection and inspect availability behaviour.
- Compare: selected QoS behaviour using controlled faults or prepared traces.
  Explain that transport delivery does not establish physical execution.
- Investigate: a request issued while the device is unavailable; inspect what the
  application can actually conclude. Avoid replaying stale actuation requests.
- Keep: annotated event sequence, including data age and observed state.

## E13 - Verify transport, identity, and permissions

- Start: broker TLS endpoint, trusted test CA, distinct client credentials, and
  narrowly assigned topic permissions. Secrets are distributed outside notebooks/Git.
- Do: connect with verification enabled and perform an allowed publication.
- MCU task: configure the trusted identity and endpoint in the ESP32 example,
  change the selected trust configuration for the controlled rejection test,
  and restore the verified configuration. Keep secrets outside committed code.
- Investigate: untrusted CA, wrong credentials, and a denied topic operation.
  Inspect the relevant client/server evidence for each rejection.
- Keep: sanitized outcomes and explanation of encryption, authentication, and authorization.
  Never resolve a certificate fault by disabling verification.

## E14 - Exchange a small LoRa payload

- Start: two configured radio fixtures and supported regional settings.
- Do: send a known compact payload; inspect received signal information; compare
  two permitted settings with matched sender/receiver configuration.
- Discuss: payload size, airtime, reporting frequency, range, and energy tradeoffs.
- Investigate: a deliberate configuration mismatch, then restore communication.
- Keep: observations and a justified reporting choice. A short indoor trial does
  not establish maximum range or field reliability.

## E15 - Trace a LoRaWAN uplink

- Start: operating gateway/TTN setup, device configuration, provisioned identity,
  compatible firmware, and payload decoder.
- Do: use a prejoined device; inspect its saved join trace, then send a measurement; find gateway/network/application
  observations and the decoded payload. Change the MCU reporting interval or a
  documented payload field in code and follow the change through the network.
- Investigate: a prepared join-failure trace or a controlled instructor-led fault.
- Keep: labelled architecture, join trace identified by origin, and physical-to-payload mapping.
  A supplied capture can support analysis but must be identified as a capture.

## E16 - Integrate TTN application data

- Start: independently provisioned node/application feed, MQTT access, compact
  payload specification, decoder example, and scheduled downlink controls.
- Do: receive an uplink through application MQTT, decode its fields and units,
  follow a changed node payload field (the starter supplies one if used alone) through the prepared decoder, then inspect a downlink
  received after a Class A uplink.
- Investigate: missing observations and a delayed downlink; distinguish reception
  opportunities from application processing delay.
- Keep: complete message path and timing sketch. Explain why time-sensitive load
  protection belongs locally, independent of a scheduled remote downlink.

## E17 - Drive a load and enforce a local rule

- Start: verified low-voltage load, suitable MOSFET/transistor driver and protection,
  separate load power where required, and a standalone sensor/control example.
- Do: compare off/on/PWM operation; change the input across thresholds; add or
  adjust hysteresis through the supplied implementation.
- Investigate: disconnect networking; observe the defined local behaviour.
- Keep: observed physical outcomes, circuit responsibility, and an explanation
  of why a GPIO does not directly supply an arbitrary actuator.

## E18 - Measure power and compare duty cycles

- Start: board-level current/power measurement capable of resolving the relevant
  modes, prepared wake/sample/transmit/sleep example, and fixed observation intervals.
- Do: measure active, idle, and sleep operation; compare two reporting intervals.
  Include wake/reconnect overhead and attached peripherals in the measurement boundary.
- Calculate: P = U * I; E = P * t for a constant segment; sum segment energies;
  Iavg = sum(Ik * tk) / sum(tk) under the stated voltage assumptions.
- Discuss: RC storage versus battery storage; regulated supply, charging controller,
  protection, capacity assumptions, and usable rather than nominal stored energy.
- Keep: baseline, revised run, complete cycle timing, measured energy, and limitations.
  If the meter cannot resolve sleep current, report the measurement limit.

## E19 - Nearby BLE interaction (optional)

Use a standalone board and a prepared GATT client. Find the advertised device, read its characteristic, change the value or advertised name in ESP32 code and reconnect. Record what was discoverable before connecting and what required a connection. This card has no scheduled contact time.

## E20 - Ask for a reading and check the answer (planned, unit 5.3)

The operator asks whether the last two readings support “the room is warming.” The LLM helps phrase the answer. Its host owns the MCP client, which discovers and calls tools on the self-written SNode.C MCP server. That server queries the existing backend. The ESP32 supplies the physical measurements.

1. Start the supplied independent stack with a known device, seeded history, complete server registration/transport and an already configured host. Change the firmware report period. Warm the prepared temperature probe gently in your hand and check that the ESP32 reports degrees Celsius. Describe the probe reading separately from any claim about the whole room. Check the ordinary HTTP history before opening the host.
2. Complete the two handlers and their schemas from the local starter. `current_measurement(device)` returns device, observation ID, value, unit and sample time, or a missing-data result. `recent_history(device, limit)` accepts an integer from 1 to 10 and returns ordered records with the same fields. Query existing state on each call. Test one unknown device and an out-of-range limit.
3. Ask the operator’s question. Inspect the tool names, arguments, returned records and the assistant’s answer. Quote the two IDs and calculate the change using their timestamps. If a tool returns insufficient evidence, explain what additional reading would settle the question. Save a sanitized call transcript.

## E21 - Did the requested action happen? (planned, unit 6.3)

A service operator asks for a brief indicator pulse while checking the station. Start from an independent copy of the working stack with read tools, MQTT bridge, a prepared ESP32 LED node and a fresh command ID. E20 student code is unnecessary.

1. Add `pulse_indicator(device, duration_ms)` to the SNode.C MCP server. Declare integer bounds of 100–500 ms and reject unknown devices. Submit accepted arguments through the existing application command interface. Return the request ID and acceptance status. An acceptance has no observed duration yet.
2. Follow that ID from the host’s MCP call through the backend and MQTT to the ESP32. Observe the LED and compare the node’s timestamped on/off reports with a local observation. Change the firmware’s local maximum from 500 to 250 ms. Repeat a 400 ms request and explain the device’s enforced limit. Time the pulse locally on the node.
3. Try 900 ms, disconnect the node, then repeat with only a stale last report. Record validation rejection, availability and evidence age separately. Keep transport delivery, node report and physical observation in separate columns. Do not replay an expired pulse on reconnect.
4. Choose a water, energy or other stakeholder task for PCO. Name one read tool, a permissible action, its local limit and the evidence the operator would need. Record one assumption to test next semester.
