"""Plot original ADC console captures, or the illustrative CSV, as an SVG."""

import csv
import math
from pathlib import Path
import sys
from xml.sax.saxutils import escape

HEADER = ["ms", "counts", "mV", "mean_mV", "resistance_ohm", "index_pct", "status"]


def read_trace(path):
    samples = []
    saw_header = False
    last_ms = -1
    with path.open(encoding="utf-8-sig", newline="") as capture:
        for row in csv.reader(capture):
            if row == HEADER:
                saw_header = True
            elif saw_header and len(row) == len(HEADER) and row[0].isdigit():
                timestamp = int(row[0])
                if timestamp <= last_ms:
                    raise ValueError(f"{path}: captures must contain one run with increasing times")
                last_ms = timestamp
                samples.append((timestamp, float(row[2]), float(row[3])))
    if len(samples) < 2:
        raise ValueError(f"{path}: include the header and at least two sample rows")
    start = samples[0][0]
    return [((time - start) / 1000, raw, mean) for time, raw, mean in samples]


def trace_paths(samples, column, x, y):
    parts = []
    pen_down = False
    for sample in samples:
        voltage = sample[column]
        if math.isfinite(voltage):
            command = "L" if pen_down else "M"
            parts.append(f"{command}{x(sample[0]):.1f},{y(voltage):.1f}")
        pen_down = math.isfinite(voltage)
    return " ".join(parts)


def render(paths, output):
    traces = [read_trace(path) for path in paths]
    end = max(trace[-1][0] for trace in traces)
    height = 278 * len(traces) + 35
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}">',
        f'<rect width="900" height="{height}" fill="white"/>',
        '<g font-family="sans-serif" fill="#222">',
    ]
    for index, (path, samples) in enumerate(zip(paths, traces)):
        top = 25 + index * 278
        base = top + 195

        def x(time):
            return 86 + 765 * time / end

        def y(voltage):
            return base - 163 * voltage / 3300

        label = "illustrative ADC data" if path.name == "light-example.csv" else "ADC console capture"
        elements.append(f'<text x="86" y="{top}" font-size="17">{escape(path.name)} · {label}</text>')
        elements.append(f'<path d="M86,{top + 28} V{base} H851" fill="none" stroke="#222"/>')
        for voltage in (0, 1000, 2000, 3300):
            elements.append(f'<text x="15" y="{y(voltage) + 4:.1f}" font-size="12">{voltage} mV</text>')
        for tick in range(6):
            seconds = end * tick / 5
            elements.append(f'<text x="{x(seconds):.1f}" y="{base+20}" text-anchor="middle" font-size="12">{seconds:.2f} s</text>')
        for column, color in ((1, "#777"), (2, "#0055cc")):
            elements.append(f'<path d="{trace_paths(samples, column, x, y)}" stroke="{color}" stroke-width="2" fill="none"/>')
    elements.append(
        f'<text x="86" y="{height - 18}" font-size="14">Grey: sampled voltage. Blue: rolling mean. Time starts at the first row in each run.</text>'
    )
    elements.append("</g></svg>")
    output.write_text("\n".join(elements), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit("Usage: plot-light.py INPUT.csv [SECOND.csv] OUTPUT.svg")
    try:
        render([Path(name) for name in sys.argv[1:-1]], Path(sys.argv[-1]))
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
