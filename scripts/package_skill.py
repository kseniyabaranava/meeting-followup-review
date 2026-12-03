"""Build the portable, documentation-only skill ZIP and its checksum."""

import argparse
import hashlib
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = "followup-and-requirements"
FIXTURE = ROOT / "docs" / "release-daily-synthetic-transcript.md"


def members():
    yield "SKILL.md", ROOT / "SKILL.md"
    for path in sorted((ROOT / "references").glob("*.md")):
        yield path.relative_to(ROOT).as_posix(), path
    yield "assets/release-daily-synthetic-transcript.md", FIXTURE
    license_file = ROOT / "LICENSE"
    if license_file.is_file():
        yield "LICENSE", license_file


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True, help="Version such as 0.1.0")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-zA-Z0-9.-]+)?", args.version):
        parser.error("Use a version such as 0.1.0 or 0.1.0-rc.1")
    files = list(members())
    if not any(name.startswith("references/") for name, _ in files):
        parser.error("The skill references are missing.")
    for _, path in files:
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(ROOT):
            parser.error(f"Missing or invalid package input: {path.name}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    artifact = args.output_dir / f"{SKILL}-v{args.version}.zip"
    with ZipFile(artifact, "w") as archive:
        for name, path in files:
            entry = ZipInfo(f"{SKILL}/{name}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
    artifact.with_suffix(".zip.sha256").write_text(f"{digest}  {artifact.name}\n", encoding="ascii")
    print(artifact)


if __name__ == "__main__":
    main()
