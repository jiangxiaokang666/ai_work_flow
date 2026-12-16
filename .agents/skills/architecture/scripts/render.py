"""Render local standalone PlantUML files to sibling SVG previews."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET


def command(jar):
    if not jar and shutil.which("plantuml"):
        return ["plantuml"]
    if not jar:
        jars = (Path.home() / ".vscode/extensions").glob("jebbs.plantuml-*/plantuml.jar")
        jar = max(jars, key=lambda p: p.stat().st_mtime, default=None)
    if not jar or not Path(jar).is_file() or not shutil.which("java"):
        raise ValueError("Install a local PlantUML CLI or set PLANTUML_JAR and install Java")
    return ["java", "-Djava.awt.headless=true", "-jar", str(jar)]


def render(cmd, path):
    source = path.read_text(encoding="utf-8-sig").strip()
    if (source.count("@startuml") != 1 or source.count("@enduml") != 1
            or not source.startswith("@startuml") or not source.endswith("@enduml")):
        raise ValueError(f"{path}: expected one @startuml ... @enduml")
    result = subprocess.run(
        cmd + ["-charset", "UTF-8", "-tsvg", "-pipe", "-failfast2", "-nometadata"],
        input=source.encode(), capture_output=True, timeout=90,
        env=dict(os.environ, PLANTUML_SECURITY_PROFILE="SANDBOX"))
    if result.returncode:
        raise ValueError(f"{path}: {result.stderr.decode(errors='replace')}")
    root = ET.fromstring(result.stdout)
    if root.tag != "{http://www.w3.org/2000/svg}svg" or root.get("data-diagram-type") == "ERROR":
        raise ValueError(f"{path}: invalid preview")
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--jar", default=os.getenv("PLANTUML_JAR"))
    parser.add_argument("--check", action="store_true", help="report stale previews without writing")
    args = parser.parse_args()
    paths = sorted(args.path.rglob("*.puml")) if args.path.is_dir() else [args.path]
    if not paths or any(p.suffix != ".puml" or not p.is_file() for p in paths):
        parser.error("expected a .puml file or a directory containing diagrams")
    cmd = command(args.jar)
    stale = False
    for path in paths:
        svg = path.with_suffix(".svg")
        data = render(cmd, path)
        if svg.exists() and svg.read_bytes() == data:
            print("OK", path)
        elif args.check:
            print("STALE", path)
            stale = True
        else:
            svg.write_bytes(data)
            print("WROTE", svg)
    return int(stale)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, ET.ParseError, subprocess.TimeoutExpired) as exc:
        sys.exit(str(exc))
