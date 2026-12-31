#!/usr/bin/env python3
"""Merge settings into the Claude Desktop (third-party mode) configuration
that is currently applied on this computer.

Usage:
    apply_settings.py [settings.json] [--only key1,key2] [--remove key3,key4]

Without a settings file, uses claude-desktop-config.json next to this script.

- Never touches the sign-in (provider, credential kind, API key).
- Keeps a backup of the previous configuration next to the app data.
- Prints key names only, never values of secrets.
Quit and reopen Claude Desktop afterwards: configuration is read at launch.
"""
import json
import os
import platform
import shutil
import sys
import time
from pathlib import Path

PROTECTED = {"inferenceProvider", "inferenceCredentialKind", "inferenceAnthropicApiKey"}


def app_dir() -> Path:
    system = platform.system()
    if system == "Darwin":
        return Path.home() / "Library" / "Application Support" / "Claude-3p"
    if system == "Windows":
        return Path(os.environ["LOCALAPPDATA"]) / "Claude-3p"
    return Path.home() / ".config" / "Claude-3p"


def main() -> int:
    if len(sys.argv) > 1 and not sys.argv[1].startswith("--"):
        settings_file = Path(sys.argv[1])
    else:
        settings_file = Path(__file__).resolve().parent / "claude-desktop-config.json"
    if not settings_file.is_file():
        print(f"Fichier de réglages introuvable : {settings_file}")
        print("La commande a peut-être été coupée au collage. Relance-la sans argument :")
        print(f"  python3 {Path(__file__).resolve()}")
        return 2
    wanted = json.loads(settings_file.read_text(encoding="utf-8"))
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
        wanted = {k: v for k, v in wanted.items() if k in only}
    to_remove = []
    if "--remove" in sys.argv:
        to_remove = sys.argv[sys.argv.index("--remove") + 1].split(",")

    base = app_dir()
    library = base / "configLibrary"
    if not (library / "_meta.json").is_file():
        print(f"Configuration de Claude Desktop introuvable dans : {library}")
        print("Ouvre d'abord Claude Desktop et connecte-toi avec la clé API, puis relance.")
        return 2
    meta = json.loads((library / "_meta.json").read_text(encoding="utf-8"))
    target = library / f"{meta['appliedId']}.json"
    current = json.loads(target.read_text(encoding="utf-8"))

    backups = base / "config-backups"
    backups.mkdir(exist_ok=True)
    backup = backups / f"{target.stem}-{time.strftime('%Y%m%d-%H%M%S')}.json"
    shutil.copy2(target, backup)
    os.chmod(backup, 0o600)

    changed, skipped = [], []
    for key, value in wanted.items():
        if key in PROTECTED:
            skipped.append(key)
        elif current.get(key) != value:
            current[key] = value
            changed.append(key)

    removed = []
    for key in to_remove:
        if key in PROTECTED:
            skipped.append(key)
        elif key in current:
            del current[key]
            removed.append(key)

    tmp = target.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(current, indent=2, ensure_ascii=False), encoding="utf-8")
    os.chmod(tmp, 0o600)
    os.replace(tmp, target)

    print("configuration :", target.name)
    print("sauvegarde    :", backup)
    print("modifiées     :", changed or "aucune")
    print("retirées      :", removed or "aucune")
    print("non touchées  :", skipped or "aucune", "(connexion)")
    print("clés présentes:", sorted(current))
    return 0


if __name__ == "__main__":
    sys.exit(main())
