"""Verify the shipped programs and the student download route."""

import configparser
import os
from pathlib import PurePosixPath
import re
import sys
import zipfile


def check_firmware(context):
    """Check all independent starters, then compile each with both toolchains."""
    session, source, build, metadata = context.paths
    projects = sorted((session / "exercises").glob("*/platformio.ini"))
    canonical = sorted((source / "firmware").glob("*/src/main.cpp"))
    context.check(
        [p.parent.name for p in projects] == [p.parents[1].name for p in canonical]
        and bool(projects),
        "Shipped PlatformIO project set differs from canonical firmware or is empty",
    )
    manifest = [session / "exercises/README.md"]
    board = metadata["arduino_board"]
    core = ":".join(board.split(":")[:2])
    version = metadata["arduino_core"]
    installed = context.run(["arduino-cli", "core", "list"], "arduino-core")
    core_ready = bool(re.search(rf"^{re.escape(core)}\s+{re.escape(version)}\s", installed, re.M))
    context.check(core_ready, f"Arduino CLI requires installed core {core}@{version}")

    libraries = metadata.get("arduino_libraries", [])
    if libraries:
        installed_libraries = context.run(["arduino-cli", "lib", "list"], "arduino-libraries")
        for library in libraries:
            name, version = library.rsplit("@", 1)
            context.check(bool(re.search(rf"^{re.escape(name)}\s+{re.escape(version)}\s",
                                         installed_libraries, re.M)),
                          f"Arduino CLI requires installed library {library}")

    for ini in projects:
        project = ini.parent
        name = project.name
        cpp = project / "src/main.cpp"
        sketches = list(project.glob("arduino/*/*.ino"))
        template = source / "firmware" / name / "src/main.cpp"
        files = [ini, project / "README.md", cpp, template, *sketches]
        available = all(context.tracked_file(path) for path in files)
        context.check(available and len(sketches) == 1, f"{name}: starter files missing or untracked")
        if not available or len(sketches) != 1:
            continue
        sketch, = sketches
        manifest.extend([ini, project / "README.md", cpp, sketch])
        program = template.read_bytes()
        context.check(program == cpp.read_bytes() == sketch.read_bytes(), f"{name}: firmware bytes differ")
        context.check(
            not re.search(rb"//\s*\[s\d+:[^]]+\]", program),
            f"{name}: source-reference marker comment",
        )
        config = configparser.ConfigParser(interpolation=None)
        config.read(ini)
        environments = [key.removeprefix("env:") for key in config if key.startswith("env:")]
        pio_path = build / "platformio" / name
        env = {
            **os.environ,
            "PLATFORMIO_WORKSPACE_DIR": str(pio_path),
            "PLATFORMIO_BUILD_DIR": str(pio_path / "build"),
            "PLATFORMIO_LIBDEPS_DIR": str(pio_path / "libdeps"),
        }
        context.check(bool(environments), f"{name}: no PlatformIO environments")
        for environment in environments:
            context.run(
                ["pio", "run", "-d", project, "-e", environment], f"pio-{name}-{environment}", env=env
            )
        if core_ready:
            context.run(
                ["arduino-cli", "compile", "--fqbn", board, "--build-path",
                 build / "arduino" / name, sketch.parent], f"arduino-{name}"
            )

    archive = session / "resources" / f"{session.name}-code.zip"
    if context.check(context.tracked_file(archive), f"ZIP missing or untracked: {archive}"):
        check_archive(context, archive, manifest, [p.parent.name for p in projects])


def check_archive(context, archive, manifest, projects):
    session, _, build, metadata = context.paths
    top = session.name
    target = build / "zip"
    with zipfile.ZipFile(archive) as bundle:
        entries = bundle.namelist()
        paths = {name: PurePosixPath(name) for name in entries}
        if not context.check(
            len(paths) == len(entries)
            and all(len(path.parts) >= 2 and path.parts[0] == top and ".." not in path.parts
                    and "\\" not in name for name, path in paths.items()),
            f"{archive}: unsafe or duplicate ZIP members",
        ):
            return
        expected = {f"{top}/{path.relative_to(session).as_posix()}": path for path in manifest}
        project_list = f"{top}/projects.txt"
        resources = {
            name: session / paths[name].relative_to(top)
            for name in paths if paths[name].parts[1] == "resources"
        }
        expected.update(resources)
        plot = metadata.get("zip_plot")
        required = {f"{top}/resources/{plot[key]}" for key in ("script", "sample")} if plot else set()
        context.check(
            set(entries) == set(expected) | {project_list} and required <= set(entries),
            f"{archive}: ZIP project or required resource inventory differs",
        )
        if project_list in paths:
            context.check(
                bundle.read(project_list).decode().splitlines() == projects,
                f"{archive}: projects.txt differs from shipped projects",
            )
        for name, path in expected.items():
            context.check(
                name in paths and context.tracked_file(path) and bundle.read(name) == path.read_bytes(),
                f"{name}: ZIP member missing or differs from tracked source",
            )
        if plot and required <= set(entries):
            bundle.extractall(target)
    if plot and required <= set(entries):
        starter = target / top / "exercises" / plot["project"]
        output = starter / "response.svg"
        output.unlink(missing_ok=True)
        context.run(
            [sys.executable, f"../../resources/{plot['script']}",
             f"../../resources/{plot['sample']}", output.name], "zip-plot", cwd=starter
        )
        context.check(output.is_file() and "<svg" in output.read_text(), "ZIP plot did not produce an SVG")
