# Session v2 Definition of Done

Run the automatic checks with `make check-session N=NN`. Read the review
candidates printed by the step scan. Record the evidence for each manual
criterion alongside the release review.

## Automatic

- [Automatic] Find exactly one theory profile frame and matching bookmark for each interface declared in session.json.

- [Automatic] In Sessions 2 and later, reject the course introduction and repeated generic setup, workflow, capture, submission and troubleshooting pages or blocks.
- [Automatic] In Sessions 2 and later, require stable named destinations for cross-deck PDF links and reject typed cross-deck page references.

- [Automatic] Resolve repository links and heading anchors in tracked READMEs and student guides.
- [Automatic] Resolve the session PDF and course PDF repository URLs against tracked targets and export the public paths.
- [Automatic] Resolve internal PDF destinations, page links and bookmarks in both rendered and published material.
- [Automatic] In each release build, check starter-folder links on every exercise lead and assignment page that uses a starter, and on each named starter in an Open step. Export page and target coverage.
- [Automatic] Compile to scratch and reject any overfull boxes.
- [Automatic] Check the rendered and published page counts against the session metadata.
- [Automatic] Check that the rendered numbers in each exercise run from 1 without gaps, duplicates or resets. Use one exercise list key and put all ☀ actions after the core. Check that the last literal core settings match the shipped defaults or documented alternate configuration and are saved and deployed before the working observation.
- [Automatic] Reject typed source line numbers and reference-marker comments in canonical firmware.
- [Automatic] Reject literal Topic, Exercise and Assignment numbers in slide source.
- [Automatic] Reject runtime theme patches in session and shared course sources.
- [Automatic] Scan theory source and rendered theory pages, including figure labels, for GPIO numbers, numbered interface controllers, and practical terms or run steps.
- [Automatic] Scan the action sources for compound actions, detached prose, linear conditional fixes, manual list counters, role-label heads and “follow Run”. Allow one sentence immediately below an assignment file table that links to the shared photo rule. Report ambiguous candidates for manual adjudication.
- [Automatic] Check that the generated PlatformIO and Arduino sources are byte-identical to their canonical firmware.
- [Automatic] Build each shipped PlatformIO project.
- [Automatic] Compile each shipped Arduino sketch with ESP32 core 2.0.11.
- [Automatic] Check ZIP membership and byte identity, extract it, and produce an SVG from its example data when the session ships a plot route.
- [Automatic] Assert that the notebook is ignored and assignment log files are includable.
- [Automatic] When a comparison commit is supplied, produce a content diff for PDF text, student guides and firmware.

## Manual review

- [Manual] Put the profiles first in a topic's theory and use the fixed capability rows in order. Check that each bus figure shows multiple devices and their selection mechanism. Verify specified speeds and limits against primary sources. When comparing interfaces, check the matching table rows, signal-diagram links and legibility at projection size.

- [Manual] Verify the Session 1 course introduction, native structure pages in each deck, descriptive navigation and matching topic, exercise and assignment labels in the outline.
- [Manual] In Sessions 2 and later, verify that only new material appears, then follow each shared setup, workflow, submission and recovery reference to the matching Session 1 destination.
- [Manual] Verify a motivated continuing project story, theory, a concrete hardware/software example and a handover for each topic.
- [Manual] Recalculate every worked example, formula, unit and limiting case independently.
- [Manual] Distinguish anti-aliasing and the Nyquist sampling condition from the sample density needed to record a curve.
- [Manual] Walk the transitions between topics, from theory to the first bench action, between action slides and from exercises to assignments.
- [Manual] Walk through home setup from a fresh machine, a core exercise and a complete assignment using the published material and the Session 1 sections it links to.
- [Manual] Check that every core student action is a single imperative step with an identifiable control, input or physical endpoint and an observable result where needed.
- [Manual] Inspect automatic step-scan candidates, lettered substep purposes, attached expectations and recoveries, continuation numbering and the two-line limit.
- [Manual] Match figures and excerpts to generated step numbers in either column. Allow a left-column figure when the right column carries an alternative procedure. Check that both IDE action routes are explicit.
- [Manual] Place each figure beside its explanation and use page references for repeats by default. Allow intentional reuse across parts for different purposes, such as course motivation and a topic story, or for appendix reference.
- [Manual] Inspect figures for the circuit, label, plot-origin and spacing rules, including actual wiring, orientation, pins and both probe positions.
- [Manual] Compare generated references, excerpts and expected output against the starter. Check multi-edit instructions for line-shift safety.
- [Manual] Inspect slides at 110 dpi and projection size, including code, table headings, reading order and whitespace.
- [Manual] Check the parts quantities, project coverage, lesson pacing, optional routes, checkpoint and local notebook footers.
- [Manual] Verify P-dependent assignments, one evidence set per pair, explicit file paths and complete Done when criteria.
- [Manual] Check the shared submission procedure for privacy-safe commit identity, fork updates, photo guidance and the GDPR/DSG notice.
- [Manual] Remove legacy terms and delivery paths, authoring notes, internal status and requests for personal data from student material.
- [Manual] Verify published material remains equivalent in format-only revisions. Review every diff for changes to actions, commands, values or grading.
- [Manual] Rehearse on the course hardware and distinguish measured results from calculations and examples.
