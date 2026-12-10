# IoT Foundations slides

- **[Course overview](iot-foundations-lecture.tex)** — Edit the session summaries. The [shared introduction](course-introduction.tex) supplies the lecturer, STO–PCO example and six-session map in both the overview and Session 1.
- **[Workshop guide](iot-foundations-workshop.tex)** — Maintain the working and submission route for the session decks.

## First session

- **[Session deck source](../session-01/slides/session-01.tex)** — The master title and shared introduction lead to the native session opening. The main source includes the home setup, theory topics, bench preparation, paired exercises, assignments, formulas and appendix in that order.
- **[Reusable tutorial layout](session-layout.tex)** — Keep tutorial actions, the assigned figure or output, checkpoint and notebook together.
- **[Session format and page plan](../../planning/session-format-v2.md)** — Check the page budget and the owner’s slide plan.
- **[Figure inventory](figures/README.md)** — Reuse the conceptual and practical diagrams at their specified scale.
- **[Student entry](../../STO/sessions/session-01/README.md)** — Open the deck, setup guide, notebook template, exercises and assignments.

Run `make session-01` for the single session deck, or `make slides` for both course guides and the current session publications. The Session 1 source uses this directory for shared TeX, the theme, figures and assets. The course guides read topic numbers from the Session 1 build’s LaTeX labels. Session 1 and guide intermediates go to `/tmp/codex/build/STO-PCO-planing/session-01/`. Sessions 2–6 are planned.

## Story and teaching direction across the six sessions

Use an opening situation where it makes the concept easier to understand. State it
in a few sentences, ask a prediction, then let the experiment supply the evidence.
Avoid suspense, invented stakeholders, or a fictional character recurring without purpose.

| Experiment | Opening situation | The question leading into the topic |
| --- | --- | --- |
| E01 | A buoy keeps sending data after an update | How do we know the code we changed is running? |
| E02 | A plant monitor loses its LED pin and cannot read a resistive sensor | Why that value, and where does the supply voltage go? |
| E03 | A greenhouse sensor reacts late and misses brief changes | What can make an electrical response take time? |
| E04 | A museum button reports phantom, duplicate and missed presses | What voltage does an open switch actually define? |
| E05 | Two temperature displays disagree slightly | Which part is raw measurement, calibration, or noise? |
| E06 | A small weather station needs another sensor | How can two wires connect multiple addressed devices? |
| E07a | A museum badge reader fails when another device joins the bus | Which device is selected and drives the reply? |
| E07b | A buoy's GPS stream becomes unreadable after an update | How does the receiver find each bit without a shared clock? |
| E08 | A device joins Wi-Fi but cannot reach its service | Which connection succeeded and which boundary failed? |
| E09 | A browser asks a station for its latest observation | What exactly travels in the request and response? |
| E10 | A room felt too warm earlier, but is comfortable now | How can history answer what the current value cannot? |
| E11 | A dashboard and a logger both need one measurement | How can the device publish without knowing every consumer? |
| E12 | A remote switch request succeeds on screen but the lamp stays off | What do message delivery and physical completion each prove? |
| E13 | A device reaches a service with an unfamiliar identity | How does it know whom to trust and what it may do? |
| E14 | A garden shed lies beyond the convenient Wi-Fi coverage | What can a small radio message achieve, and at what cost? |
| E15 | Several outdoor stations share network infrastructure | What does the gateway do, and what do other network components do? |
| E16 | A remote station reports occasionally and receives settings later | When can the station receive a command? |
| E17 | A small fan rapidly switches around a threshold | How should local control handle changing measurements? |
| E18 | A battery station spends most of its day waiting | Which activities actually dominate its energy demand? |
| E19 (optional) | A nearby device offers a quick local interaction | When is BLE useful, and when is another connection more suitable? |
| E20 | An operator asks whether the last two readings indicate warming | Which observation IDs, units and timestamps support the answer? |
| E21 | An operator asks for a brief indicator pulse | What evidence distinguishes the request, delivery and physical outcome? |

Later sessions retain their accepted course sequence. These story prompts are a
content plan, not additional units or finished slide decks. The PCO project remains open.
