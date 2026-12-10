import os
from pathlib import Path

LINE = "Your session has expired, please log in again. Your work didn't crash, wasn't deleted, and can't be recovered \u2014 it simply stopped believing in you."

def main():
    if not (1 <= len(LINE) <= 199):
        raise SystemExit("entry line must be 1-199 characters")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", str(Path(__file__).resolve().parent))
    out_path = Path(out) if Path(out).is_absolute() else Path(bot_dir) / out
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
