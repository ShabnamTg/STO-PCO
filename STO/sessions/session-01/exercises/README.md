# Session 1 exercise starters

**Goal.** Run each circuit from the corresponding starter and compare the result with your prediction.

1. Choose the starter named on your exercise slide.

   → Expect: The same seven starters are available in your clone and the code ZIP.

2. Predict its behaviour.
3. Run it with the steps below.
4. Compare the result with your prediction.
5. Keep the result in your pair’s notebook.

## Choose a starter

| Starter | Exercise | What to observe |
| --- | --- | --- |
| [e01-blink](e01-blink/) | 1.1 · Prove which firmware runs | Version 1 startup text and one flash per group. |
| [e02-led](e02-led/) | 1.2 · Protect an LED, read a divider | Steady GPIO23 output through a 330 Ω LED resistor. |
| [e02-divider](e02-divider/) | 1.2 · Protect an LED, read a divider | GPIO34 tap voltage from two 10 kΩ resistors. |
| [e03-rc](e03-rc/) | 1.3 · Record and read a charging curve | The 100 µF capacitor charges and discharges. |
| [e04-level](e04-level/) | 1.4 · Count every press once | A referenced button input reads 1 released and 0 pressed. |
| [e04-edges](e04-edges/) | 1.4 · Count every press once | Falling-edge timestamps show contact bounce. |
| [e04-debounce](e04-debounce/) | 1.4 · Count every press once | Stable presses count once while the heartbeat flashes. |

## Open, build, upload and monitor

### PlatformIO in VS Code

**Goal.** Use the project's preconfigured build settings.

1. Open the starter folder containing `platformio.ini`.

   → Expect: The project selects `esp32dev`, Espressif32 6.4.0 and the Arduino framework.

2. Click **Build** without needing a connected board.

   → Expect: `[SUCCESS]` in Terminal.

3. Plug in USB.
4. Close any open monitor.
5. Click **Upload**.
6. Click **Monitor**.

   → Expect: The project's output at 115200 baud.

### Arduino IDE

**Goal.** Run the same starter code as a sketch.

1. Install Espressif ESP32 core 2.0.11.
2. Open the `.ino` under `arduino/<sketch-name>/`.
3. Select **ESP32 Dev Module**.
4. Select 4 MB flash.
5. Select upload speed 115200.
6. Click **Verify** without needing a connected board.

   → Expect: The compiled sketch size in Output.

7. Plug in USB.
8. Select your port.
9. Close any open monitor.
10. Click **Upload**.
11. Open **Serial Monitor** at 115200 baud.

    → Expect: The same output as the PlatformIO starter because both formats use identical code.
