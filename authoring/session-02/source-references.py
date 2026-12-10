"""Generate slide line numbers and excerpts from the canonical starter code."""

from pathlib import Path
import sys
from textwrap import dedent

# Each reference gives the first statement's unique prefix and how many lines
# to show. Use zero for a line number that needs no accompanying excerpt.
references = {
    "e05-adc": {
        "adc-window": ("constexpr unsigned WINDOW =", 6),
        "adc-report": ("constexpr unsigned REPORT_MS =", 0),
        "adc-supply": ("constexpr float SUPPLY_MV =", 0),
        "adc-dark": ("constexpr float DARK_MV =", 0),
        "adc-calibration": ("constexpr float DARK_MV =", 2),
        "adc-light": ("constexpr float LIGHT_MV =", 0),
        "adc-read": ("const unsigned raw =", 3),
        "adc-index": ("const float mean = sum", 3),
        "adc-dac-mode": ("constexpr DacMode DAC_MODE =", 0),
        "adc-dac-hold": ("constexpr int DAC_HOLD_CODE =", 0),
    },
    "e06-i2c": {
        "i2c-address": ("constexpr uint8_t ADDRESS =", 4),
        "i2c-mode": ("constexpr uint8_t MODE =", 0),
        "i2c-report": ("constexpr unsigned REPORT_MS =", 0),
        "i2c-dark": ("constexpr float DARK_MV =", 2),
        "i2c-lux": ("const float lux =", 2),
    },
    "e07-spi": {
        "spi-cs": ("constexpr int CS_PIN =", 2),
        "spi-version": ("const byte version =", 2),
    },
    "e07-uart": {
        "uart-loop": ("constexpr bool LOOPBACK =", 4),
        "uart-position": ("constexpr bool SHOW_POSITION =", 0),
        "uart-baud": ("constexpr unsigned RX_BAUD =", 0),
    },
}

firmware = Path(__file__).resolve().parent / "firmware"
definitions = ["% Generated from the canonical Session 2 firmware."]

for project, entries in references.items():
    source = firmware / project / "src/main.cpp"
    lines = source.read_text().splitlines()
    for key, (prefix, length) in entries.items():
        matches = [index for index, line in enumerate(lines) if line.lstrip().startswith(prefix)]
        if len(matches) != 1:
            raise ValueError(f"{source}: {key} needs one match for {prefix!r}, found {len(matches)}")
        start, = matches
        definitions.append(rf"\expandafter\def\csname s02-line-{key}\endcsname{{{start + 1}}}")
        if length:
            end = start + length
            if end > len(lines):
                raise ValueError(f"{source}: {key} excerpt extends past the source")
            definitions.extend([
                rf"\expandafter\def\csname s02-last-{key}\endcsname{{{end}}}",
                rf"\begin{{SaveVerbatim}}{{{key}}}",
                dedent("\n".join(lines[start:end])).rstrip(),
                r"\end{SaveVerbatim}",
            ])

output = Path(sys.argv[1])
contents = "\n".join(definitions) + "\n"
if not output.exists() or output.read_text() != contents:
    output.write_text(contents)
