"""Ufuk Efe Kaya • Yalnızca Sysmac araçlarını açan Türkçe başlatıcı."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kontrol", action="store_true", help="Araç bağlantısını denetle ve çık.")
    parser.add_argument("--yaz", action="store_true", help="Sysmac Studio proje yazımını aç.")
    args = parser.parse_args()
    if args.yaz and sys.platform != "win32":
        parser.error("Proje yazımı için Windows ve Sysmac Studio gerekir.")
    backend = {
        "vendor": "sysmac",
        "software": "Sysmac Studio 1.47 (NX/NJ)",
        "command": sys.executable,
        "cwd": str(ROOT / "backends" / "sysmac"),
        "args": ["-m", "sysmac_mcp", "--gui-python", sys.executable],
        "timeout_s": 960,
    }
    if args.yaz:
        backend["args"].append("--allow-write")
    else:
        backend["deny"] = ["write_program", "build", "read_program"]
    with tempfile.TemporaryDirectory(prefix="uek-sysmac-") as folder:
        config = Path(folder) / "sysmac.json"
        config.write_text(json.dumps({"backends": {"sysmac": backend}}), encoding="utf-8")
        command = [sys.executable, "-m", "multiplc", "--config", str(config)]
        if args.kontrol:
            command.append("--check")
        return subprocess.run(command, cwd=ROOT, check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
