# Prepare for Session 2

Use Session 1 for [tool installation](../session-01/setup.md#install-and-check-your-toolchain),
[fork and clone setup](../session-01/setup.md#fork-and-clone-your-own-working-copy),
[commit identity](../session-01/setup.md#set-your-commit-identity) and
[serial capture](../session-01/setup.md#save-output-you-can-evaluate).

## Update your fork

**Goal.** Bring the four current starters into your local clone.

1. Choose **Sync fork → Update branch** in your fork on GitHub.
2. Pull in the terminal at the root of your clone.

   ~~~sh
   git pull
   ~~~

   → Expect: Git updates the clone or reports that it is current.

   ✗ If not: Use the [Session 1 fork recovery steps](../session-01/setup.md#update-your-fork).

## Install the Arduino reader library

**Goal.** Use the same RC522 driver release as the PlatformIO project.

1. Open Arduino IDE's **Library Manager** from the sidebar.
2. Search for **MFRC522**.
3. Select **MFRC522 by GithubCommunity**.
4. Select version **1.4.12**.
5. Click **Install**.

   → Expect: Library Manager shows version 1.4.12 installed.

## Build the ADC starter

**Goal.** Check your toolchain with the first Session 2 project.

1. Open [e05-adc](exercises/e05-adc/README.md) in your IDE.
2. Click Build in [VS Code](../session-01/setup.md#use-the-vs-code-buttons) or Verify in [Arduino IDE](../session-01/setup.md#use-arduino-ide).

   → Expect: The build succeeds with the ESP32 disconnected.
