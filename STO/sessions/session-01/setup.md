# Set up your tools and capture the first run

**Goal.** Arrive with a working ESP32 build and learn how to save its output.

1. Complete tool installation before Session 1 with PlatformIO in VS Code as the main toolchain, Arduino IDE as the supported alternative, and ★ PlatformIO CLI as optional.

   → Expect: The toolchain can compile your source and write the result to the ESP32.

2. Fork the course repository.
3. Clone your fork.
4. Check that origin points to your fork.
5. Build [e01-blink](exercises/README.md) once at home.

   → Expect: The first build may download several hundred MB and needs no connected board.

## Install and check your toolchain

### Install PlatformIO in VS Code

**Goal.** Set up an editor with the ESP32 build tools.

1. Download [Visual Studio Code](https://code.visualstudio.com/Download).
2. Install VS Code for your OS.
   - a. **Windows.** Run the installer.
   - b. **macOS.** Move the app to Applications.
   - c. **Linux.** Install the package for your distribution.
3. Open VS Code.
4. Open **View → Extensions**.
5. Search for **@id:platformio.platformio-ide**.
6. Click **Install** for **PlatformIO IDE**.

   → Expect: PlatformIO Home and the PlatformIO icon on the left.

   ✗ If not:
   - a. Open **View → Output**.
   - b. Select **PlatformIO** in the channel list.
   - c. On Debian or Ubuntu, check that `python3-venv` is installed.

7. Open the PlatformIO terminal with its status-bar icon.

   ✗ If not: Open the ant icon → **Quick Access → Miscellaneous → PlatformIO Core CLI**.

8. Check the Core version in the PlatformIO terminal.

   ~~~sh
   pio --version
   ~~~

   → Expect: The Core version.

   ✗ If not: Switch from the normal VS Code terminal to the PlatformIO terminal.

[Official editor setup](https://docs.platformio.org/en/stable/integration/ide/vscode.html)

### Install Python 3 for plotting

**Goal.** Make the plot script available with either IDE.

1. Set up Python for your OS.
   - a. **Windows.** Run the [python.org standalone installer](https://www.python.org/downloads/windows/).
   - b. **macOS.** Run the [python.org macOS installer](https://www.python.org/downloads/macos/).
   - c. **Linux.** Start with the version check below.
2. Select **Add python.exe to PATH** on Windows.
3. Keep the Python launcher on Windows.
4. Open a new terminal.
   - a. **Windows.** Open PowerShell.
   - b. **macOS.** Open Terminal.
   - c. **Linux.** Open your terminal app.
5. Check your Python version.
   - a. **Windows.** Run:

     ~~~powershell
     py --version
     ~~~

     → Expect: Python 3 and its version.

   - b. **macOS.** Run:

     ~~~sh
     python3 --version
     ~~~

     → Expect: Python 3 and its version.

   - c. **Linux.** Run:

     ~~~sh
     python3 --version
     ~~~

     → Expect: Python 3 and its version.

     ✗ If not: Install the `python3` package with your package manager.

   ✗ If not: Reopen the terminal after installation or use the [spreadsheet method](#plot-without-python) to plot the CSV.

### Install PlatformIO for a system terminal

**Goal.** Run PlatformIO Core outside VS Code with the optional CLI.

#### Install Core without VS Code

**Goal.** Add Core on a computer that does not already have it through VS Code.

1. Install Python 3 first.
2. Save the official [get-platformio.py installer](https://raw.githubusercontent.com/platformio/platformio-core-installer/master/get-platformio.py).
3. Enter the directory containing the download with `cd`.

   → Expect: Your shell is in the directory containing the installer.

4. Run the installer for your OS.
   - a. **Windows.** Run:

     ~~~powershell
     py get-platformio.py
     ~~~

     → Expect: Installation completes.

   - b. **macOS.** Run:

     ~~~sh
     python3 get-platformio.py
     ~~~

     → Expect: Installation completes.

   - c. **Linux.** Run:

     ~~~sh
     python3 get-platformio.py
     ~~~

     → Expect: Installation completes.

#### Set up your shell

**Goal.** Make the Core already installed by VS Code or the installer available in a system terminal.

1. Follow [Install Shell Commands](https://docs.platformio.org/en/stable/core/installation/shell-commands.html) for your OS.
2. Open a new terminal.
3. Check Core.

   ~~~sh
   pio --version
   ~~~

   → Expect: The Core version.

   ✗ If not: Check the Core directory on PATH, the list of directories the shell searches, before reopening the terminal.

[PlatformIO's installer instructions](https://docs.platformio.org/en/stable/core/installation/methods/installer-script.html)

### Install Arduino IDE and ESP32 support

**Goal.** Set up the supported Arduino IDE alternative with the ESP32 board core that supplies its compiler and libraries.

1. Download [Arduino IDE 2](https://www.arduino.cc/en/software/), version **2.3.11 or later** for full-output copy.
2. Install Arduino IDE for your OS.
   - a. **Windows.** Run the installer.
   - b. **macOS.** Move Arduino IDE to Applications.
   - c. **Linux.** Make the AppImage executable.
3. Open Arduino IDE (open the AppImage on Linux).

   ✗ If not: Use the [Arduino installation guide](https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-downloading-and-installing).

4. Open the settings.
   - a. **Windows.** Open **File → Preferences**.
   - b. **macOS.** Open **Arduino IDE → Settings**.
   - c. **Linux.** Open **File → Preferences**.
5. Paste this address into **Additional Boards Manager URLs**.

   ~~~text
   https://espressif.github.io/arduino-esp32/package_esp32_index.json
   ~~~

6. Confirm the settings.
7. Open **Tools → Board → Boards Manager**.
8. Search for **esp32** by **Espressif Systems**.
9. Choose **2.0.11**.
10. Click **Install**.
11. Select **ESP32 Dev Module** in **Tools → Board → esp32**.

    ✗ If not: Check the package URL and installed version before reopening the IDE.

12. Check **Tools → Flash Size → 4MB (32Mb)**.
13. Check **Tools → Upload Speed → 115200**.

[Arduino IDE 2.3.11 release notes](https://github.com/arduino/arduino-ide/releases/tag/2.3.11) · [Espressif setup guide](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html)

## Fork and clone your own working copy

**Goal.** Make your own copy on GitHub (a fork) and on your computer (a clone).

1. Sign in to GitHub.
2. Open the [course repository](https://github.com/VOC-FH/STO-PCO).
3. Choose **Fork**.
4. Select your account as **Owner**.
5. Choose **Create fork**.
6. Open **Code → HTTPS** on your fork.
7. Copy the URL.

   → Expect: The URL includes your username.

8. Install [Git](https://git-scm.com/downloads).
9. Check Git in a terminal.

   ~~~sh
   git --version
   ~~~

   → Expect: The Git version.

10. Enter the parent directory for your coursework with `cd`.

    → Expect: Your shell is in the chosen parent directory.

11. Clone your fork, substituting its HTTPS URL for the placeholder.

    ~~~sh
    git clone <fork HTTPS URL>
    ~~~

    → Expect: Git creates a local `STO-PCO` folder.

12. Enter the cloned folder.

    ~~~sh
    cd STO-PCO
    ~~~

    → Expect: Your terminal is at the clone's root.

13. Check the remote.

    ~~~sh
    git remote -v
    ~~~

    → Expect: Both `origin` entries point to your fork.

    ✗ If not: Copy the URL from your fork and correct the remote with the command below, substituting that URL.

    ~~~sh
    git remote set-url origin <fork HTTPS URL>
    ~~~

    → Expect: Git returns to the prompt without output.

14. Open the folder containing `platformio.ini` for PlatformIO or the matching `.ino` for Arduino IDE.
15. Save your edits in the local working copy.

### Set your commit identity

**Goal.** Record a coursework alias and private email before your first commit.

1. Open **Settings → Emails** on GitHub.
2. Enable **Keep my email addresses private**.
3. Copy the GitHub no-reply address shown there.
4. Set the alias in the clone's root terminal.

   ~~~sh
   git config user.name "<coursework alias>"
   ~~~

   → Expect: The prompt returns without output.

5. Set the no-reply address in the same terminal.

   ~~~sh
   git config user.email "<GitHub no-reply address>"
   ~~~

   → Expect: The prompt returns without output.

[GitHub’s commit email guide](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

### Keep your notebook local

**Goal.** Keep tutorial evidence on your computer and send graded files to GitHub.

1. Create `STO/sessions/session-01/notebook/` in your local clone.
2. Save a copy of the [notebook template](notebook-template.md) as `STO/sessions/session-01/notebook/README.md`.
3. Keep your ungraded notes, captures and plots there.

   → Expect: Git ignores the notebook folder; never use `git add -f` on its files.

4. Copy the graded logs, plots, values and text to `STO/sessions/session-01/assignments/assignment-1.y/p<PP>/`.
5. Commit as in the [Session 1 submission guide](assignments/README.md); upload no personal data (GDPR/DSG).
6. Push as in the submission guide.

   ✗ If not: Sign in to GitHub from VS Code before retrying **Sync Changes**.

7. Take the kit home for the assignments.
8. Return it at Session 2.

### Update your fork

**Goal.** Bring your copy up to date with the course repository.

1. Open your fork on GitHub.
2. Choose **Sync fork → Update branch**.
3. Pull from the clone's root terminal.

   ~~~sh
   git pull
   ~~~

   → Expect: Git updates your clone or reports it is already up to date.

   ✗ If not: If Git would overwrite unstaged edits:
   - a. Save a copy of the edited starter elsewhere.
   - b. Restore only that starter, substituting its path.

     ~~~sh
     git restore -- <file>
     ~~~

     → Expect: Only the named starter is restored; `assignments/` and your ignored notebook are unaffected.

   - c. Retry the pull.

     ~~~sh
     git pull
     ~~~

     → Expect: Git updates your clone.

[GitHub’s fork sync guide](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork)

## Build and run the same blink program

**Goal.** Use Build or Verify to compile, Upload to write to the board and Monitor to read its output.

1. Stop after one successful build at home; building needs no connected board.
2. Follow the upload and monitor steps in Before you start, after Topics 1.1–1.4 and the break.
3. Start Exercise 1.1 after Before you start.

### Use the VS Code buttons

**Goal.** Run Blink and keep its version 1 banner as a baseline.

1. Open **File → Open Folder**.
2. Select `STO/sessions/session-01/exercises/e01-blink` in your clone.

   → Expect: Explorer shows `platformio.ini` and `src/main.cpp`.

3. Click the status-bar **✓ Build** button.

   → Expect: Terminal reports **[SUCCESS]** after downloading the pinned toolchain on the first build.

   ✗ If not: Check that the open folder itself contains `platformio.ini`.

4. Plug in USB using a data cable.
5. Check the selected port.

   → Expect: PlatformIO detects the port when only your ESP32 is connected.

   ✗ If not:
   - a. Select the ESP32's port in the prompt.
   - b. For multiple devices, compare the device list before and after connecting.

     ~~~sh
     pio device list
     ~~~

     → Expect: A new port for your ESP32 when it is connected.

   - c. Set `upload_port = PORT` under `[env:esp32dev]` in `platformio.ini`, using the actual port name.
   - d. Set `monitor_port = PORT` in the same section, using the actual port name.

6. Leave Monitor closed for the upload; close it with **Ctrl+C** or its terminal trash icon.
7. Click **→ Upload**.

   → Expect: Terminal reports **[SUCCESS]**.

   ✗ If not: Use the [connection fixes](#fix-a-missing-or-busy-port).

8. Click the **Monitor** plug.

   → Expect: **115200 baud**, the serial link speed from `platformio.ini`.

9. Press **RST** on the board.

   → Expect: `E01 blink code: version 1 on GPIO2` and timestamped `on` and `off` rows.

10. Keep the banner as your Exercise 1.1 baseline.
11. Close Monitor before another upload.
12. Open the next project folder when you switch projects.

### Run the equivalent terminal commands

**Goal.** Run the same trial in the PlatformIO terminal or configured system terminal.

1. Enter the starter folder from your clone.

   ~~~sh
   cd "STO/sessions/session-01/exercises/e01-blink"
   ~~~

   → Expect: The current folder contains `platformio.ini`.

2. Build; no connected board is needed.

   ~~~sh
   pio run
   ~~~

   → Expect: **[SUCCESS]**.

   ✗ If not: Check that `platformio.ini` is in the current folder.

3. Plug in USB.
4. List the devices.

   ~~~sh
   pio device list
   ~~~

   → Expect: The ESP32's port, such as `COM3`, `/dev/ttyUSB0` or `/dev/cu.usbserial-0001`.

5. Substitute the actual port for `PORT` in the two commands below.
6. Upload the firmware.

   ~~~sh
   pio run -t upload --upload-port PORT
   ~~~

   → Expect: **[SUCCESS]** before you start the monitor.

7. Open the monitor with logging.

   ~~~sh
   pio device monitor --port PORT --baud 115200 -f default -f log2file
   ~~~

   → Expect: `--- Logging an output to` followed by the path.

8. Press **RST**.

   → Expect: The same version 1 banner and pulse rows as in VS Code.

9. Type `a` or `d` into Monitor when the button tutorial asks.
10. Finish capture with **Ctrl+C**.
11. Enter the next project folder before running these commands for another lab.

### Use Arduino IDE

**Goal.** Run the identical starter as an Arduino sketch.

1. Open **File → Open**.
2. Select `STO/sessions/session-01/exercises/e01-blink/arduino/e01_blink/e01_blink.ino`.
3. Check **Tools → Board** for **ESP32 Dev Module**.
4. Click **✓ Verify** without needing a connected board.

   → Expect: **Output** shows the compiled sketch size.

   ✗ If not: Check the first error, board and core version.

5. Plug in USB.
6. Select the new port in **Tools → Port**.
7. Click **→ Upload**.

   → Expect: **Done uploading**.

8. Open **Tools → Serial Monitor**.
9. Select **115200 baud**.
10. Press **RST**.

    → Expect: The version 1 banner.

11. Keep the version 1 banner as your Exercise 1.1 baseline.
12. Select **No line ending** when sending input in Exercise 1.4.
13. Type `a` or `d` as requested by the exercise.
14. Press **Enter**.
15. Close Serial Monitor before editing and uploading again.
16. Edit the setting named in the deck in your `.ino`.

    → Expect: The same code and line numbers as in `src/main.cpp`.

17. Save.
18. Click **Verify**.
19. Click **Upload**.
20. Reopen Serial Monitor.
21. Open the matching `.ino` for the next exercise.

### Fix a missing or busy port

**Goal.** Identify the correct port and leave it free for the uploader.

1. Check the port list after connecting the ESP32.

   → Expect: A new port for your ESP32.

   ✗ If not:
   - a. Compare the device list before and after plugging in a known USB data cable.
   - b. **Windows.** Use the CP210x driver linked in the [board reference](resources/board-photo-and-pinout/README.md).
   - c. **macOS.** Use the CP210x driver linked in the [board reference](resources/board-photo-and-pinout/README.md).
   - d. **Linux.** Check your groups:

     ~~~sh
     groups
     ~~~

     → Expect: `dialout` or the equivalent group on your distribution.

   - e. **Linux.** Add your account when `dialout` is missing on a distribution that uses this group.

     ~~~sh
     sudo usermod -aG dialout "$USER"
     ~~~

     → Expect: The command returns without an error.

   - f. **Linux.** Sign out after changing your groups.
   - g. **Linux.** Sign back in.

2. Keep the port free by closing other monitors before uploading or changing tools.
3. Click **Upload**.

   → Expect: **[SUCCESS]** in PlatformIO or **Done uploading** in Arduino IDE.

   ✗ If not:
   - a. For a busy port, close Monitor before retrying.
   - b. For a boot-mode error, hold **BOOT** while **Connecting...** appears.
   - c. Release **BOOT** when writing starts.

4. Select **115200 baud** in Monitor.
5. Press **RST**.

   → Expect: Readable text in Monitor.

   ✗ If not:
   - a. Check the selected port.
   - b. Select **115200 baud**.
   - c. Press **RST**.

## Save output you can evaluate

**Goal.** Save a compile or upload result from the build console, or output from the running program in Serial Monitor.

### Capture a PlatformIO log

**Goal.** Save the original serial output to a file.

1. Check the logging filter under `[env:esp32dev]` in `platformio.ini`.

   → Expect: `monitor_filters = log2file`, already set in RC and edges.

   ✗ If not: Add that setting.
2. Save.
3. Open the Monitor plug before resetting or arming the program; the [terminal route](#run-the-equivalent-terminal-commands) supplies the logging filter explicitly.

   → Expect: `--- Logging an output to` and a path such as `logs/device-monitor-YYMMDD-HHMMSS.log` in the project.

   ✗ If not: Check the project folder and logging filter.

4. Note the full path.
5. Press **Ctrl+C** after the output arrives.
6. Open the file.
7. Check for the expected header and the last row you need.

[PlatformIO capture instructions](https://docs.platformio.org/en/stable/core/userguide/device/cmd_monitor.html#capture-output-to-a-file)

### Copy Arduino serial output to a file

**Goal.** Keep a plain-text copy of the Arduino Serial Monitor output.

1. Open **Tools → Serial Monitor**.
2. Set **115200 baud**.
3. Clear the output before resetting or arming the board.
4. Click the monitor's output area after the run.
5. Select all output.
   - a. **Windows.** Press **Ctrl+A**.
   - b. **macOS.** Press **Cmd+A**.
   - c. **Linux.** Press **Ctrl+A**.
6. Copy the selection.
   - a. **Windows.** Press **Ctrl+C**.
   - b. **macOS.** Press **Cmd+C**.
   - c. **Linux.** Press **Ctrl+C**.
7. Paste into a plain-text editor.
8. Save the file.
9. Check the first header and last relevant row before closing Monitor.

   ✗ If not: If only the visible text was copied, update Arduino IDE or switch to the [PlatformIO monitor command](#run-the-equivalent-terminal-commands) after closing Arduino Serial Monitor; the uploaded sketch stays on the board.

### Capture with Arduino CLI

**Goal.** Save output-only trials to a terminal log after uploading from Arduino IDE.

1. Set up [Arduino CLI](https://arduino.github.io/arduino-cli/latest/installation/).
2. Initialise the CLI's tools.

   ~~~sh
   arduino-cli core update-index
   ~~~

   → Expect: The core indexes update.

3. Close Arduino Serial Monitor.
4. List the boards.

   ~~~sh
   arduino-cli board list
   ~~~

   → Expect: A port for the connected board.

5. Substitute that port for `PORT` below.
6. Start the capture for your OS.
   - a. **Windows (PowerShell 7).** Run:

     ~~~powershell
     arduino-cli monitor --port PORT --protocol serial --config baudrate=115200 --quiet | Tee-Object -FilePath run.log
     ~~~

     → Expect: The monitor opens and writes to `run.log`.

   - b. **macOS.** Run:

     ~~~sh
     arduino-cli monitor --port PORT --protocol serial --config baudrate=115200 --quiet | tee run.log
     ~~~

     → Expect: The monitor opens and writes to `run.log`.

   - c. **Linux.** Run:

     ~~~sh
     arduino-cli monitor --port PORT --protocol serial --config baudrate=115200 --quiet | tee run.log
     ~~~

     → Expect: The monitor opens and writes to `run.log`.

   ✗ If not: Check the [monitor command reference](https://arduino.github.io/arduino-cli/latest/commands/arduino-cli_monitor/) if a port option is unsupported.

7. Press **RST** once the monitor opens.
8. Wait for the trial to finish.
9. Stop the monitor with **Ctrl+C**.
10. Open `run.log`.
11. Keep the header and numeric rows.

### Evaluate and save the evidence

**Goal.** Preserve original readings and calculate the quantities each exercise asks for.

1. Keep the Blink banner and at least two complete groups, or at least four groups from your edited program for Assignment 1.1.
2. Match the reported version to the visible pulse count.
3. Subtract consecutive timestamps to find the lit and dark intervals.
4. Compare the first ON timestamps of successive groups for the period.
5. Enter `exercises/e03-rc` in the clone or extracted ZIP for the RC plot.
6. Substitute the full path to the PlatformIO log or Arduino plain-text capture for `PATH_TO_LOG`, keeping the quotes.
7. Plot both phases.
   - a. **Windows.** Run:

     ~~~powershell
     py ../../resources/plot-rc.py "PATH_TO_LOG" rc-10k.svg
     ~~~

     → Expect: `rc-10k.svg` in the project folder.

   - b. **macOS.** Run:

     ~~~sh
     python3 ../../resources/plot-rc.py "PATH_TO_LOG" rc-10k.svg
     ~~~

     → Expect: `rc-10k.svg` in the project folder.

   - c. **Linux.** Run:

     ~~~sh
     python3 ../../resources/plot-rc.py "PATH_TO_LOG" rc-10k.svg
     ~~~

     → Expect: `rc-10k.svg` in the project folder.

8. Open the SVG.

   → Expect: Charge and discharge traces; the script skips banners.

9. Keep `phase,t_ms,adc_mV` and the numeric phase 1 and 2 rows as `rc-10k.csv`, preserving commas without monitor timestamps.
10. Repeat for `rc-22k.csv` and `rc-22k.svg`.
11. Compare the bracketing samples around 63.2% of the measured step.
12. Select **No line ending** if using Arduino IDE to send button commands; Arduino CLI capture is for output-only trials.
13. Send `a` in the PlatformIO VS Code or terminal monitor, or in Arduino IDE Serial Monitor.

    → Expect: The armed message.

14. Press and release ten times.
15. Send `d` the same way.

    → Expect: A count, overflow flag, `edge,t_us` header and timestamp rows.

16. Save the dump as `edges.txt`.
17. Compare the edge count with the physical presses.
18. Look for closely spaced edges.
19. Keep the CSVs, SVGs and `edges.txt` beside `STO/sessions/session-01/notebook/README.md` on your computer.
20. Record the source version, settings, predicted and observed results.
21. Use the [submission checklist](assignments/README.md) for graded files.

### Plot without Python

**Goal.** Make a two-series chart of the capacitor response in a spreadsheet.

1. Open the CSV in LibreOffice Calc, Excel or Google Sheets.
2. Choose comma as the separator.

   → Expect: Three columns `phase`, `t_ms`, `adc_mV`.

   ✗ If not: Reopen with comma separation.

3. Make columns **Time (ms)**, **Charge (mV)** and **Discharge (mV)** on a new sheet.
4. Copy all `t_ms` values into the time column.
5. Copy phase 1 `adc_mV` into Charge at the matching rows.
6. Copy phase 2 `adc_mV` into Discharge at the matching rows.
7. Leave the other cells blank.
8. Select the three columns.
9. Insert an **XY scatter** chart.
10. Set Time as X.
11. Add Charge and Discharge as the two Y series.

    → Expect: One rising and one falling series.

    ✗ If not: Check the chart type and series selections if you see one line joining the phases.

12. Click the chart in Google Sheets for SVG export.
13. Open **More (⋮) → Download as → SVG**.
14. Open the SVG.

    → Expect: Both phases and both axes are labelled.

15. Use the assignment file name for graded work.

[Google Sheets chart export](https://support.google.com/docs/answer/1047436)
