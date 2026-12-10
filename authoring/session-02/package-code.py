"""Package each canonical starter for PlatformIO, Arduino IDE and ZIP download."""

from pathlib import Path
import json
import zipfile
from zipfile import ZipInfo


def package(source):
    session = source.parents[1] / "STO" / "sessions" / source.name
    firmware = source / "firmware"
    settings = (firmware / "platformio-template.ini").read_bytes()
    programs = sorted(firmware.glob("*/src/main.cpp"))
    if not programs:
        raise ValueError(f"No starter sources under {firmware}")

    packages = [session / "exercises/README.md"]
    projects = []
    for program in programs:
        project = program.parents[1].name
        sketch = project.replace("-", "_")
        target = session / "exercises" / project
        # Put author-written READMEs beside the generated files before packaging.
        packages.append(target / "README.md")
        projects.append(project)
        contents = program.read_bytes()
        files = {
            "platformio.ini": settings + (b"\nlib_deps = miguelbalboa/MFRC522@1.4.12\n"
                                           if project == "e07-spi" else b""),
            "src/main.cpp": contents,
            f"arduino/{sketch}/{sketch}.ino": contents,
        }
        for filename, data in files.items():
            path = target / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            packages.append(path)

    metadata = json.loads((source / "session.json").read_text())
    plot = metadata.get("zip_plot")
    if plot:
        packages.extend(session / "resources" / plot[key] for key in ("script", "sample"))
    with zipfile.ZipFile(session / "resources" / f"{session.name}-code.zip", "w",
                         compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in packages:
            name = f"{session.name}/{path.relative_to(session).as_posix()}"
            bundle.writestr(ZipInfo(name), path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
        bundle.writestr(f"{session.name}/projects.txt", "\n".join(projects) + "\n")
    print(f"Packaged {len(projects)} starters for {session.name}.")


if __name__ == "__main__":
    package(Path(__file__).resolve().parent)
