import os
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    message = "fix: Friday 16:58 deploy double-charged checkout; now charges once"
    (output_dir / "entry.txt").write_text(message + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
