"""Scan authored action structure and flag language for human review."""

from collections import Counter
from pathlib import Path
import re
import subprocess

from check_links import markdown, nodes, read_pdf


ROLE = r"Why|Prepare|Wire|Code|Do|Expect|If not|Run"
VERB = (
    r"add|bring|build|change|check|choose|click|clone|close|commit|compare|connect|copy|"
    r"create|delete|download|edit|enable|enter|fit|hold|include|install|keep|measure|"
    r"move|open|plug|press|pull|push|record|release|remove|replace|reset|restore|"
    r"run|save|select|set|show|start|stop|switch|take|tally|unplug|update|upload|use|verify|wire"
)
COMPOUND = re.compile(rf"(?:,?\s+(?:and then|then|and)|[.;])\s+(?:{VERB})\b", re.I)
CONDITIONAL = re.compile(r"\b(?:if|unless|when)\b", re.I)
TERMINAL = re.compile(r"^(?:git (?:--version|clone|config|remote|pull|restore|status)|pio |arduino-cli |"
                      r"py(?:thon3)? |cd |sudo |ls |Get-PnpDevice|Get-ChildItem|dmesg)\b", re.I)
THEORY = re.compile(
    r"\b(?:breadboards?|(?:power|[+−]) rails?|jumpers?|(?:red|black) probes?|"
    r"rows? [A-Z]?\s*\d+|columns? [A-J]\b|GPIO[\s~_-]*\d+|pin[ \t~_-]*\d+|"
    r"(?:UART|SPI|I2C)[ \t~_-]*[0-3]|ADC[~_-]*[0-2]|"
    r"(?:ADC|SDA|SCL|SCK|MOSI|MISO|CS[1-3]?|RST|TXD?|RXD?)[ \t~]*(?:[:=]|\()[ \t~]*\d+|"
    r"e\d{2}-[\w-]+|USB out|Unplug USB|Checkpoint|Notebook|In class|"
    r"(?:Open|Close|Click) (?:Serial )?Monitor|platformio\.ini|main\.cpp)\b|"
    r"\\(?:begin\{steps\}|(?:build|upload|monitor|capture)step\b|deploy\b|"
    r"excerpt\b|sourceline\b|sourcerange\b|expect\b)",
    re.I,
)


def text(value):
    """Plain words from Pandoc inlines, with code treated as one atom."""
    if isinstance(value, list):
        return "".join(text(item) for item in value)
    if not isinstance(value, dict):
        return ""
    kind, body = value["t"], value.get("c")
    if kind == "Str":
        return body
    if kind in {"Space", "LineBreak", "SoftBreak"}:
        return " "
    if kind == "Code":
        return "<code>"
    if kind in {"Link", "Image", "Span"}:
        return text(body[1])
    return text(body)


def review_action(action, location, findings):
    if re.match(r"\s*(?:→ Expect|✗ If not|[a-z]\.\s+\*\*)", action, re.I):
        return
    if COMPOUND.search(action):
        findings.append(("compound action", location, action))
    if CONDITIONAL.search(action):
        findings.append(("conditional", location, action))


def markdown_steps(context, path, findings, counts):
    location = path.relative_to(context.root).as_posix()
    blocks = markdown(path)
    body = path.read_text()
    context.check(not re.search(r"\bfollow (?:the )?run\b", body, re.I), f"{location}: follow Run")
    context.check(
        not re.search(rf"^\s*(?:\d+[.)]|[-*])\s+\*\*(?:{ROLE})\s*[.:]", body, re.I | re.M),
        f"{location}: role-label step head",
    )
    sections = [[]]
    for block in blocks:
        if block["t"] == "Header":
            sections.append([])
        else:
            sections[-1].append(block)
    assignment_checklist = path.parent.parent.name == "assignments" and path.parent.name.startswith("assignment-")
    photo_link_seen = False
    for section in sections:
        kinds = {block["t"] for block in section}
        if "OrderedList" not in kinds and not (assignment_checklist and "Table" in kinds):
            continue
        for index, block in enumerate(section):
            if block["t"] not in {"Para", "Plain"}:
                continue
            paragraph = text(block["c"])
            if paragraph.startswith("Goal.") or all(
                item["t"] in {"Link", "Space", "SoftBreak", "LineBreak"}
                for item in block["c"]
            ):
                continue
            if assignment_checklist and not photo_link_seen and index and section[index - 1]["t"] == "Table":
                targets = [link[2][0] for link in nodes(block, "Link")]
                if (targets == ["../README.md#save-and-submit-in-your-fork"]
                    and re.fullmatch(r"[^.!?]+\.", paragraph)
                    and re.search(r"\bphoto\b", paragraph, re.I) and not COMPOUND.search(paragraph)):
                    photo_link_seen = True
                    continue
            findings.append(("prose outside list", location, paragraph))
    for _, steps in nodes(blocks, "OrderedList"):
        for step in steps:
            counts["Markdown steps"] += 1
            if step and step[0]["t"] in {"Para", "Plain"}:
                review_action(text(step[0]["c"]), location, findings)
            check_commands(context, step, location)
            for block in step:
                if block["t"] == "BulletList":
                    for substep in block["c"]:
                        check_commands(context, substep, location)


def check_commands(context, blocks, location):
    commands = 0
    for block in blocks:
        if block["t"] in {"Para", "Plain"} and text(block["c"]).startswith("✗ If not:"):
            commands = 0
        if block["t"] == "CodeBlock":
            commands += 1
            context.check(
                commands == 1 and len(block["c"][1].splitlines()) == 1,
                f"{location}: multiple commands or command lines in one step",
            )


def tex_steps(context, path, findings, counts):
    location = path.relative_to(context.root).as_posix()
    body = re.sub(r"(?<!\\)%[^\n]*", "", path.read_text())
    context.check(not re.search(r"\bfollow (?:the )?run\b", body, re.I), f"{location}: follow Run")
    context.check(
        not re.search(r"\\(?:setcounter|addtocounter)\s*\{enum[ivx]+\}", body, re.I),
        f"{location}: manual list counter",
    )
    context.check(
        not re.search(rf"\\item\s*(?:\[|\s*\\textbf\{{)(?:{ROLE})\s*[.:\]}}]", body, re.I),
        f"{location}: role-label step head",
    )
    event = re.compile(
        r"\\(?:(begin|end)\{(steps|substeps)\}(?:\{[^}]+\})?|"
        r"(item)\b(.*?)(?=\\(?:item\b|expect\{|ifnot\{|begin\{substeps\}|end\{(?:steps|substeps)\})|\Z))",
        re.S,
    )
    depth = 0
    for match in event.finditer(body):
        if match[1]:
            if match[1] == "begin":
                depth += 1
                context.check(depth <= 2, f"{location}: step nesting exceeds one sublevel")
            else:
                depth -= 1
        elif depth == 1:
            raw = match[4]
            line = body.count("\n", 0, match.start()) + 1
            counts["TeX steps"] += 1
            for sentence in re.findall(r"^[ \t]*\n[ \t]*\n[ \t]*([A-Z][^\n]*)", raw, re.M):
                findings.append(("prose after step", f"{location}:{line}", sentence))
            action = re.split(r"\\(?:par|code\{|begin\{|end\{)|\n\s*\n", raw, maxsplit=1)[0]
            action = re.sub(r"\\(?:steplabel\{[^}]*\}|demostar\b)\\?", "", action)
            review_action(" ".join(action.split()), f"{location}:{line}", findings)
            commands = [s for s in re.findall(r"\\code\{([^{}]+)\}", raw) if TERMINAL.match(s)]
            context.check(len(commands) <= 1, f"{location}:{line}: multiple commands in one step")

    for match in re.finditer(r"\\end\{steps\}\s*\n\s*([A-Z][^\n]+)", body):
        line = body.count("\n", 0, match.start()) + 1
        findings.append(("prose after list", f"{location}:{line}", match[1]))


def check_exercise_paths(context, path, body):
    exercise = re.search(r"^\\exercise\{([^}]+)\}", body, re.M)
    if not exercise:
        return
    key = exercise[1]
    core = []
    optional_started = False
    step_lists = re.compile(r"\\begin\{steps\}\{([^}]+)\}(.*?)\\end\{steps\}", re.S)
    for section in re.split(r"(?=^\\subsection\b)", body, flags=re.M):
        heading = section.split("\n", 1)[0]
        optional = r"\optionalstep" in heading
        optional_started |= optional
        for series, steps in step_lists.findall(section):
            context.check(series == key, f"{path}: steps use {series}, expected the single series {key}")
            if not optional:
                context.check(not optional_started, f"{path}: core steps follow optional work")
                context.check(r"\begin{block}{\optionalstep" not in section,
                              f"{path}: move inline optional steps after the core")
                core.append(steps)

    steps = "\n".join(core)
    branch = re.compile(r"\\corefallback\{([^}]+)\}\{[^}]+\}(.*?)\\end\{substeps\}", re.S)
    fallback = dict(branch.findall(steps))
    steps = branch.sub(r"\\end{substeps}", steps)
    opened = re.findall(r"\\item\s+Open\s+\\sproject\{([^}]+)\}", steps)
    ends = list(re.finditer(r"\\coreend\{([^}]+)\}", steps))
    context.check(bool(ends) and [marker[1] for marker in ends] == opened,
                  f"{path}: each core starter needs a working observation in opening order")
    variants = context.metadata.get("core_fallback_defaults", {})
    context.check(set(fallback) == (variants.keys() & set(opened)),
                  f"{path}: document each alternate configuration in the shared wiring step")
    literals = re.compile(r"\\item[^\n]*?(?:Set|Change|Restore)\s+\\code\{(\w+)\s*"
                          r"(?:=\s*([^}\s]+)\}|\}\s+to\s+\\code\{([^}\s]+)\})")
    start = 0
    for end in ends:
        activity = steps[start:end.start()]
        start = end.end()
        program = context.source / "firmware" / end[1] / "src/main.cpp"
        if not context.check(program.is_file(), f"{path}: unknown core starter {end[1]}"):
            continue
        defaults = dict(re.findall(r"^\s*constexpr\s+\S+\s+(\w+)\s*=\s*([^\s;]+)\s*;",
                                   program.read_text(), re.M))
        edits = list(literals.finditer(activity))
        for name, value in {edit[1]: edit[2] or edit[3] for edit in edits}.items():
            context.check(defaults.get(name) == value,
                          f"{path}: core {end[1]} ends with {name}={value}, expected {defaults.get(name)}")
        if end[1] in fallback:
            fallback_values = {name: literal or separate for name, literal, separate
                               in literals.findall(fallback[end[1]] + "\n" + activity)}
            expected_values = defaults | variants.get(end[1], {})
            for name in fallback_values.keys() | variants.get(end[1], {}).keys():
                context.check(fallback_values.get(name, defaults.get(name)) == expected_values.get(name),
                              f"{path}: fallback {end[1]} should finish at {name}={expected_values.get(name)}")
        context.check(
            not edits or re.search(r"\\saveedit\s*\\deploy\b", activity[edits[-1].end():]),
            f"{path}: save and deploy the final {end[1]} settings before the core observation",
        )
    context.check(not re.search(r"\\(?:item|deploy|saveedit)\b", steps[start:]),
                  f"{path}: core actions follow its final working observation")


def check_steps(context, md, rendered):
    findings, counts = [], Counter()
    source = context.source
    shared = context.root / "authoring/slides"
    slides = sorted((source / "slides").rglob("*.tex")) + [
        shared / filename for filename in (
            "course-introduction.tex", "iot-foundations-lecture.tex", "iot-foundations-workshop.tex",
            "session-layout.tex", "course-repository.tex", "course-metadata.tex",
        )
    ]
    text_guides = [context.root / f for f in context.tracked
                   if (context.root / f).is_relative_to(source) and f.endswith(".md")]
    for path in slides + text_guides + [p for p in md if p.is_relative_to(context.session)]:
        location = path.relative_to(context.root).as_posix()
        body = re.sub(r"(?m)^\s*%.*$", "", path.read_text()) if path.suffix == ".tex" else path.read_text()
        context.check(
            not re.search(r"\b(?:lines?|ll\.)[ ~\t]+\d+(?!\w)", body, re.I),
            f"{location}: typed source line number",
        )
        if path.suffix == ".tex":
            context.check(
                not re.search(r"\b(?:Topic|Exercise|Assignment)s?[ ~\t]+\d+\.\d+\b", body),
                f"{location}: literal topic, exercise or assignment number",
            )
            context.check(
                not re.search(r"\\(?:patchcmd|apptocmd|pretocmd|Hy@writebookmark|orig@\w+)\b", body),
                f"{location}: runtime theme patch",
            )
            if path.name != "session-layout.tex":
                tex_steps(context, path, findings, counts)
            if path.parent == source / "slides" and context.source.name != "session-01":
                check_exercise_paths(context, path, body)

    for path in sorted(md):
        if path.is_relative_to(context.session) or path in {
            context.root / name for name in ("README.md", "STO/README.md",
                                              "STO/introduction/README.md", "STO/sessions/README.md")
        }:
            markdown_steps(context, path, findings, counts)
    theory_sources = (source / "slides/theory.tex", source / "slides/profiles.tex",
                      shared / "figures" / f"{source.name}-theory.tex")
    for theory in filter(Path.is_file, theory_sources):
        for number, line in enumerate(theory.read_text().splitlines(), 1):
            for hit in THEORY.finditer(re.sub(r"(?<!\\)%.*", "", line)):
                context.check(False, f"{theory}:{number}: practical theory term {hit[0]!r}")

    if rendered.is_file():
        for path in [rendered, context.session / rendered.name]:
            if path.is_file():
                check_theory_pages(context, path)

    report = context.artifacts / "step-review.txt"
    report.write_text("".join(f"{kind}\t{place}\t{line}\n" for kind, place, line in findings))
    print(f"Step scan: {dict(counts)}; {len(findings)} wording candidates for manual review: {report}")


def check_theory_pages(context, path):
    reader = read_pdf(path)
    chapters = {}
    bookmarks = []

    def visit(entries):
        for entry in entries:
            if isinstance(entry, list):
                visit(entry)
            else:
                title = entry.title.strip()
                page = (reader.get_destination_page_number(entry) or 0) + 1
                bookmarks.append((title, page))
                if title in {"Topics in Theory", "Exercises"}:
                    chapters[title] = page

    visit(reader.outline)
    if topics := context.metadata.get("topics"):
        labels = {name for name in reader.named_destinations if name.startswith("topic:")}
        headings = [title for title, _ in bookmarks if re.match(r"^Topic \d+\.\d+\b", title)]
        context.check(labels == {f"topic:{name}" for name in topics} and len(headings) == len(topics),
                      f"{path}: topic destinations or bookmarks differ from session.json: {topics}")
    first, following = chapters.get("Topics in Theory"), chapters.get("Exercises")
    if context.check(first is not None and following is not None and first < following,
                     f"{path}: missing or unordered theory and exercise bookmarks"):
        pages = subprocess.check_output(
            ["pdftotext", "-f", str(first), "-l", str(following - 1), path, "-"], text=True
        ).split("\f")
        for number, page in enumerate(pages, first):
            for hit in THEORY.finditer(page):
                context.check(False, f"{path}:{number}: practical theory term {hit[0]!r}")
        check_interface_profiles(context, path, reader.pages[first - 1:following - 1], first, bookmarks)
    check_exercise_numbers(context, path, reader.pages, bookmarks)


def check_exercise_numbers(context, path, pages, bookmarks):
    exercise_pages = [(title, page) for title, page in bookmarks
                      if re.match(r"^Exercise \d+\.\d+\b", title)]
    context.check(bool(exercise_pages), f"{path}: missing exercise bookmarks")
    end = next((page for title, page in bookmarks if title == "Assignments"), len(pages) + 1)
    for (title, first), last in zip(exercise_pages, [page for _, page in exercise_pages[1:]] + [end]):
        next_number = 1
        for page in range(first, last):
            numbers = [int(value) for value in re.findall(
                r"(?m)^[ \t]*(\d+)\.[ \t]+", pages[page - 1].extract_text())]
            context.check(numbers == list(range(next_number, next_number + len(numbers))),
                          f"{path}:{page}: {title} expected steps from {next_number}, found {numbers}")
            next_number += len(numbers)



def check_interface_profiles(context, path, theory_pages, first, bookmarks):
    interfaces = context.metadata.get("interfaces", [])
    if not context.check(
        isinstance(interfaces, list) and all(isinstance(name, str) and name.strip() for name in interfaces)
        and len(interfaces) == len(set(interfaces)),
        f"{path}: interfaces must list unique nonempty names",
    ):
        return
    if interfaces:
        headings = [(line.strip(), number)
                    for number, page in enumerate(theory_pages, first)
                    for line in page.extract_text().splitlines()[:3]]
        for name in interfaces:
            title = re.compile(rf"^Meet (?:the )?{re.escape(name)}\s+[–-]\s+\S")
            frames = [(heading, page) for heading, page in headings if title.match(heading)]
            context.check(len(frames) == 1, f"{path}: expected one {name} profile in theory, found {len(frames)}")
            if len(frames) == 1:
                context.check(bookmarks.count(frames[0]) == 1, f"{path}: missing or duplicate {name} profile bookmark")
