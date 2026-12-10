# Prepare for Session N

Use Session 1 for [tool installation](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/setup.md#install-and-check-your-toolchain),
[fork and clone setup](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/setup.md#fork-and-clone-your-own-working-copy),
[commit identity](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/setup.md#set-your-commit-identity) and
[serial capture](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/setup.md#save-output-you-can-evaluate).

## Update your fork

**Goal.** Bring down the current starters before class.

1. Choose **Sync fork → Update branch** in your fork on GitHub.
2. Pull in the terminal at the root of your clone.

   ~~~sh
   git pull
   ~~~

   → Expect: Git updates the clone or reports that it is current.

   ✗ If not: Use the [Session 1 fork recovery steps](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/setup.md#update-your-fork).

## Build the first starter

**Goal.** Verify that the new project builds before class.

1. Open the [first starter](exercises/starter/README.md).
2. Click Build in [VS Code](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/setup.md#use-the-vs-code-buttons) or Verify in [Arduino IDE](https://github.com/VOC-FH/STO-PCO/blob/main/STO/sessions/session-01/setup.md#use-arduino-ide).

   → Expect: The build succeeds without a connected board.
