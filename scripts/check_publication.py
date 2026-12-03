"""Check candidate tracked files for packaging mistakes and obvious private data."""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SECRET = re.compile(
    r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----|"
    r"\b(?:ghp_|github_pat_|xox[baprs]-)[A-Za-z0-9_-]{16,}|"
    r"(?:https?://)?(?:app\.notion\.com|hooks\.slack\.com|t\.me/c)/|"
    r"(?:/Users/|/home/)[\w.-]+/"
)
BLOCKED_FOLDERS = {"private", "recordings", "transcripts"}
BLOCKED_SUFFIXES = {".pem", ".key", ".m4a", ".mp3", ".mp4", ".vtt"}

def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    files = [Path(name.decode()) for name in tracked.split(b"\0") if name]
    failures = []
    for path in files:
        source = ROOT / path
        if source.is_symlink() or BLOCKED_FOLDERS.intersection(path.parts):
            failures.append(f"Unexpected path: {path}")
            continue
        if path.name.startswith(".env") or path.suffix in BLOCKED_SUFFIXES:
            failures.append(f"Unexpected file: {path}")
            continue
        if path.suffix not in {".md", ".yml", ".yaml", ".json", ".html", ".py", ".js", ".mjs", ".cjs", ".ts", ".sh", ".toml"}:
            continue
        content = source.read_text(encoding="utf-8")
        if SECRET.search(content):
            failures.append(f"Potential private data: {path}")
        if path.suffix != ".md":
            continue
        for link in re.findall(r"\]\(([^\s)]+)\)", content):
            if re.match(r"[a-z]+:|#", link):
                continue
            target = (source.parent / link.split("#", 1)[0]).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                failures.append(f"Broken relative link: {path} -> {link}")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"Checked {len(files)} tracked files.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
