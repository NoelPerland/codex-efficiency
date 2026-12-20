"""Preview or merge the portable defaults. No network or third-party dependencies."""
import argparse
import difflib
import os
from pathlib import Path
import tempfile
import time

START = "<!-- codex-efficiency:begin -->"
END = "<!-- codex-efficiency:end -->"


def merge(text, rules):
    block = f"{START}\n{rules.strip()}\n{END}"
    if START not in text and END not in text:
        if rules.strip() in text:
            return text
        return text + ("\n\n" if text else "") + block + "\n"
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise SystemExit("Ambiguous markers. Inspect AGENTS.md before continuing.")
    return text.split(START)[0] + block + text.split(END)[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="back up and write global instructions")
    args = parser.parse_args()
    home = Path(os.getenv("CODEX_HOME") or Path.home() / ".codex").expanduser()
    target = home / "AGENTS.md"
    if target.is_symlink() or (home / "AGENTS.override.md").exists():
        raise SystemExit("Linked or overriding instructions found. Review and merge manually.")
    rules = Path(__file__).with_name("DEFAULTS.md").read_text(encoding="utf-8-sig")
    raw = target.read_bytes() if target.exists() else b""
    old = raw.decode("utf-8")
    new = merge(old, rules.replace("\r\n", "\n"))
    if new == old:
        print("Already configured.")
        return
    if not args.apply:
        print("Preview only", target)
        print("\n".join(difflib.unified_diff(old.splitlines(), new.splitlines(), n=0, lineterm="")))
        return
    home.mkdir(parents=True, exist_ok=True)
    if target.exists():
        backup = home / f"AGENTS.md.bak-{time.time_ns()}"
        with os.fdopen(os.open(backup, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as file:
            file.write(raw)
        print("Backup", backup)
    with tempfile.NamedTemporaryFile(dir=home, delete=False) as file:
        tmp = Path(file.name)
        file.write(new.encode("utf-8"))
    try:
        if (target.read_bytes() if target.exists() else b"") != raw:
            raise SystemExit("Instructions changed during setup. Preview again.")
        os.replace(tmp, target)
    finally:
        tmp.unlink(missing_ok=True)
    print("Updated", target)


if __name__ == "__main__":
    main()
