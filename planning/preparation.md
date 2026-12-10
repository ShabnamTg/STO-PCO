# Teaching preparation and open decisions

Session 1 supplies complete projects, one teaching deck and a notebook template.
Later-session starter examples and infrastructure remain to be prepared. Complete the checks below before teaching; do not count
planned examples or proposed equipment as verified capabilities.

## Preparation decisions and later PCO decisions

| Decision | Proposed direction | Why it must be resolved |
| --- | --- | --- |
| Actual PCO stakeholder and task | Open; water observatory is an example | Choose before PCO implementation; not a prerequisite for STO |
| Final theme | Can change later | STO prepares common technical foundations across useful IoT systems |
| Dates | Use the [STO session dates](../STO/sessions/README.md) for current-semester preparation. Assign nine PCO sessions next semester. | Determines preparation, purchasing, and access deadlines |
| Student prerequisites | Basic C/C++, command line, and web programming | Determines necessary pre-course support and starter depth |
| Enrollment and team arrangement | STO pairs; coherent PCO project teams | Determines quantities, supervision, and final presentation time |
| ESP32 board and toolchain | Owner selected AZ-Delivery ESP32 Dev Kit C V2 with USB-C (ASIN B0D8WB3C22); PlatformIO Espressif32 6.4.0, Arduino core 2.0.11, esp32dev profile | See the [board references](../STO/sessions/session-01/resources/board-photo-and-pinout/README.md) and [workshop sources and downloads](../authoring/slides/README.md#first-session); rehearse on the actual kit |
| Sensor and actuator set | Select from useful task quantities | Determines interfaces, calibration, compatibility, and cost |
| Autonomy boundary and operating duration | Explicitly agree station-only or whole-system autonomy | Determines generation, storage, and energy budget |
| Backend/database baseline | SNode.C/MQTTSuite plus one supported database | Avoids spending class time comparing or installing many stacks |
| Network access | Local lab network plus prepared gateway/TTN application | Determines live radio and application feasibility |
| Assessment rules | Evidence-based review; weights still open | Must align with the institutional course requirements |

Record each decision here with date and rationale when made. Do not silently turn
these proposals into requirements. No project-specific sensor purchase is required
until its relevance and electrical/interface compatibility are checked.

## Equipment planning

Quantities scale with the confirmed pair/team count. This is a functional inventory,
not a priced shopping list or evidence that the equipment is already available.

| Use | Equipment to confirm | Important check |
| --- | --- | --- |
| Each STO pair | ESP32 board, known data-capable USB cable, breadboard, jumpers, meter | Flash and serial access work on the actual student computers |
| Circuit recap | LEDs, buttons, resistor assortment, capacitors | RC response is visible and all voltage/current limits are respected |
| Analog sensing | Potentiometer/reference source and suitable analog sensor | Output range, source characteristics, and calibration fit the chosen ADC |
| I2C | Supported sensor with documented address and electrical characteristics | Pull-ups and supply/signal voltage are suitable |
| SPI | Supported peripheral or suitable radio fixture | Correct pin mapping, chip select, and known working exchange |
| UART | Known-data sender or GNSS module | Logic levels, baud/framing, and indoor data availability |
| Actuation | Low-voltage load, suitable switching module/driver, supply and protection | Load/startup current, heat, flyback protection, and local limits |
| Energy experiment | Current/power measurement and suitable supply | Instruments resolve the intended modes or expose their measurement limits |
| Optional BLE | Compatible board and client | Actual variant, firmware, permissions, and discovery work |
| LoRa | Enough compatible radios for paired exchanges | Regional configuration, antenna, and permitted settings |
| LoRaWAN | Operational gateway/network/application and device identities | Coverage, joining, payload decoding, MQTT access, and downlink |
| Services | Linux host or selected supported environment, router, backend/database | Students can reach it; configuration is reproducible |
| PCO physical system | Selected water/energy sensors, fixtures, containers, load, mounting | Measurements and interactions are useful for the agreed stakeholder |
| Autonomous supply, if agreed | PV/storage, regulator/charge controller, protection, power measurement | Complete power boundary, energy budget, and operating conditions |

## Session 1 implementation status

The deck includes the selected-board photo and pinout, physical wiring and links to the seven base projects. The pair kit follows the introduction and includes access to a smartphone or camera for the assignment setup photos. The listed kit covers the four assignments without additional purchases. The owner confirmed the course board has a GPIO2 LED. Rehearse female jumper fit with one breadboard beside the ESP32 before teaching. The instructor prepares the optional Schmitt demonstration. Both source layouts compile through the pinned Arduino toolchain.
See the [instructor guide](../authoring/session-01/instructor-guide.md#software-verification) for software checks. Physical uploads, GUI operation, circuit measurements and classroom timing still require rehearsal.

## Starter material to prepare

- Every MCU experiment: complete Arduino IDE and PlatformIO (Arduino framework)
  distributions of the same experiment logic, including required variants. Link to the complete projects from the applicable session publication, pin tested
  versions, and verify build/upload/run through both routes.
- E01–E07b: separate board-specific examples, wiring diagrams, reference values,
  acquisition tools, supported drivers, and prepared protocol traces.
  In particular, prepare E02 as GPIO-driven LED plus ADC divider acquisition and
  E03 as timestamped RC acquisition with a student-editable sampling interval.
  Verify suitable GPIO load, ADC range, and meter cross-checks on the actual board.
  For E04, precheck the instructor’s 3.3 V RC/Schmitt fixture and raw/conditioned event acquisition.
  Verify both press and release, switching margins, actual bounce, and response delay.
- E08-E10: independently runnable networking, SNode.C HTTP, and history/browser
  fixtures; one fixture does not require the previous student implementation.
- E11-E13: broker/client examples, controlled faults, test CA/certificates,
  separately distributed credentials, and known permission rules.
- E14-E16: radio/LoRaWAN configurations, provisioned identities, gateway access,
  payload description/decoder, live application feed, and labelled captured traces.
- E17-E18 and optional E19: verified actuator circuit, local-rule example, sleep/power example,
  BLE example, and requirement cards from several plausible IoT applications.
- PCO: equipment inventory, stakeholder brief, interface-record template,
  acceptance matrix, energy-comparison worksheet, and handover checklist.

Starter packages must contain no shared private credentials in committed source.
Document software versions and actual board/peripheral variants after testing.
Reuse the selected toolchain across the courses where it fits; introducing a
second backend or firmware stack is not a learning objective.

## Fixtures to prepare for the revised units

These are preparation specifications for planned experiments. Supply each fixture independently, including the full service/browser code, MCU project in both layouts, configuration, expected transcript and a reset procedure. Keep credentials outside Git.

| Unit | Pre-stage before students arrive | Rehearsal evidence to record |
| --- | --- | --- |
| 3.3, E10 | SNode.C ingestion route, one observation store, ordinary history query and SSE endpoint. Seed clearly labelled history, serve the EventSource page from the same origin and establish a shared clock for sample age. | Match one physical ADC change by ID across POST, stored row, history GET and SSE event. Pause reporting during browser reconnection and verify the stale indicator. |
| 5.2, E15/E16 | Provision identities, join before class, configure gateway, decoder, application MQTT and a permitted Class A downlink. Supply an independently resettable fixture and timestamped capture for each card. | Rehearse one changed payload and downlink within the same 45 minutes. Label a capture if live radio is unavailable. |
| 5.3, E20 | Complete transport and registered read tools with editable handlers and schemas, a seeded backend, independent ESP32 project, and one configured host. | Save initialization/negotiation, discovery, current/history calls, error responses and one answer traced to measured evidence. |
| 6.3, E21 | A separate known-good starter with measurement tools, command interface, MQTT service and LED firmware. Include a request-ID trace, expiry and device-side pulse limit. | Exercise success, rejection, unavailability and stale reports. Capture the actual LED and the effect of the changed local cap; time design transfer within the unit. |

The existing SNode.C distribution supplies starting points for the E10 service and browser (the `/sse` route and `EventSource` page in `src/apps/main.cpp`), storage (`src/apps/database/testmariadb.cpp`) and MCP server (`src/apps/mcp/showcase/`). Use the revision below when preparing the independent course packages. The upstream SSE example emits demonstration events. In E10 emit the stored observation only after a successful write and use its assigned ID in the HTTP history result and the named SSE event. Supply the starter already connected to the database before class. [SNode.C sources at the inspected revision](https://github.com/SNodeC/snode.c/tree/aea9d38d05d55109d0fa5ef5c8bc3f63e6df84cd/src/apps)

**Candidate MCP baseline, inspected 29 November 2026.** SNode.C v3.3.2, commit `aea9d38d05d55109d0fa5ef5c8bc3f63e6df84cd`, includes the MCP module. Its protocol header declares revisions `2025-11-25` and `2026-07-28`. Codex CLI `0.162.1` is the candidate host. Host compatibility with the teaching server is unverified. During rehearsal record the exact server build, transport, negotiated revision, host version and one successful tool transcript here before distributing the fixture. Claude is an alternative host example.

## Preflight checks

Before STO session 1, execute E01–E04 on the selected baseline hardware and
software. Time the student actions and leave space for the discussion specified
in the schedule. Rehearse the compact SPI/UART and LoRaWAN units before their respective sessions.

Before each teaching session:

1. Start each experiment from its documented clean starting state.
2. Complete the normal path and each deliberate fault; check the stated evidence.
3. Confirm shared infrastructure can handle the expected concurrent participants.
4. Check room networking, power, serial permissions, equipment, and credentials.
5. Keep labelled captures for analysis when useful; distinguish them from live tests.

Before PCO, repeat only checks affected by changed versions, hardware, environment,
or elapsed external-service validity. Review the STO notebooks to identify gaps
requiring targeted support. Do not consume PCO with a second general introduction.

## Practical teaching risks

| Risk | Teaching response |
| --- | --- |
| Setup consumes the 19 STO units | Preflight and distribute working starters; keep installation outside experiments |
| Breadth prevents understanding | Require one purposeful change and explanation; retain introductory SPI/UART/BLE depth |
| External LoRaWAN service unavailable | Continue labelled capture analysis; record the live outcome as unverified and schedule completion |
| Meter hides sleep consumption | Report the limit; use a suitable instrument before making a battery-life claim |
| Chemistry sensor yields unstable numbers | Check calibration/maintenance; do not treat unqualified readings as scientific evidence |
| Subsystems diverge | Share interface examples early and integrate each PCO session |
| Energy goal exceeds supply capability | Measure early, revise design against agreed requirements, and record scope decisions |
| Final session cannot fit presentations | Allocate demonstration slots after team count is known; verify each team receives an assessment opportunity |
