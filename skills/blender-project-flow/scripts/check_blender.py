"""Test a fresh Blender background process, not a live MCP window. No project I/O."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys


MARKER = "BLENDER_PROJECT_FLOW_PROBE="


def inside_blender():
    import bpy

    # Do not create objects or open/save a file, even for a successful test.
    values = {
        "version": bpy.app.version_string,
        "background": bpy.app.background,
        "fresh_scene": bool(bpy.context.scene) and not bpy.data.filepath,
    }
    print(MARKER + json.dumps(values), flush=True)


def find_blender(value):
    """Only use the operator's explicit path or installed executables, never ./blender."""
    if value:
        path = Path(value).expanduser()
        if not path.is_absolute():
            raise ValueError("Specify an absolute path for --blender or BLENDER_BIN")
        candidates = [path]
    else:
        exe = "blender.exe" if os.name == "nt" else "blender"
        candidates = []
        for item in os.environ.get("PATH", "").split(os.pathsep):
            folder = Path(item.strip('"'))
            if folder.is_absolute() and folder.resolve() != Path.cwd().resolve():
                candidates.append(folder / exe)
        if os.name == "nt":
            base = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Blender Foundation"
            versions = sorted(base.glob("Blender *"), reverse=True,
                              key=lambda p: tuple(map(int, re.findall(r"\d+", p.name))))
            candidates.extend(item / exe for item in versions)
        elif sys.platform == "darwin":
            candidates.append(Path("/Applications/Blender.app/Contents/MacOS/Blender"))
        else:
            candidates.extend([Path("/usr/bin/blender"), Path("/snap/bin/blender")])
    for path in candidates:
        if path.is_file() and os.access(path, os.X_OK):
            return path.absolute()
    raise FileNotFoundError("No Blender executable found; provide --blender with its absolute path")


def probe(path, timeout):
    command = [
        str(path), "--background", "--factory-startup", "--disable-autoexec",
        "--python-exit-code", "17", "--python", str(Path(__file__).resolve()),
        "--", "--blender-project-probe",
    ]
    result = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True,
                            text=True, encoding="utf-8", errors="replace",
                            cwd=str(Path(__file__).resolve().parent), timeout=timeout)
    lines = [line[len(MARKER):] for line in result.stdout.splitlines() if line.startswith(MARKER)]
    if result.returncode or len(lines) != 1:
        raise RuntimeError(f"Blender exit {result.returncode}; expected one bpy report")
    info = json.loads(lines[0])
    if not (info.get("version") and info.get("background") and info.get("fresh_scene")):
        raise RuntimeError("Did not verify a clean background bpy scene")
    return info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", default=os.environ.get("BLENDER_BIN"),
                        help="Trusted absolute path to the Blender executable")
    parser.add_argument("--timeout", default=45, type=int, help="Timeout in seconds")
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive")
    report = {"cli": "failed", "mcp": "not_tested"}
    try:
        path = find_blender(args.blender)
        report["executable"] = str(path)
        report.update(probe(path, args.timeout))
        report["cli"] = "ok"
    except subprocess.TimeoutExpired:
        report["error"] = f"Blender did not finish within {args.timeout} seconds"
    except (OSError, ValueError, RuntimeError) as err:
        report["error"] = str(err)
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0 if report["cli"] == "ok" else 1


if __name__ == "__main__":
    if sys.argv[-2:] == ["--", "--blender-project-probe"]:
        inside_blender()
    else:
        sys.exit(main())
