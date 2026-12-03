"""Regression checks for the publication scanner using isolated synthetic files."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        scanner = root / "scripts" / "check_publication.py"
        scanner.parent.mkdir()
        shutil.copyfile(Path(__file__).with_name(scanner.name), scanner)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        for name, value in {
            "fixture.py": "gh" + "p_" + "Z" * 24,
            "fixture.js": "https://" + "app." + "notion.com/" + "fake-fixture",
        }.items():
            (root / name).write_text(f'// "{value}"\n', encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=root, check=True)
        result = subprocess.run([sys.executable, scanner], capture_output=True, text=True)
        for name in ("fixture.py", "fixture.js"):
            if result.returncode != 1 or f"Potential private data: {name}" not in result.stderr:
                raise RuntimeError(f"Scanner failed to reject synthetic data in {name}")


if __name__ == "__main__":
    main()
