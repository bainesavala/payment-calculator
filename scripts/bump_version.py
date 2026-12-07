
import sys
from pathlib import Path
from datetime import date

version_file = Path("VERSION")
changelog_file = Path("CHANGELOG.md")

release_type = sys.argv[1] if len(sys.argv) > 1 else "patch"

major, minor, patch = map(
    int, version_file.read_text().strip().split(".")
)

if release_type == "major":
    major += 1
    minor = 0
    patch = 0
elif release_type == "minor":
    minor += 1
    patch = 0
elif release_type == "patch":
    patch += 1
else:
    raise ValueError("Invalid release type")

version = f"{major}.{minor}.{patch}"
version_file.write_text(version + "\n")

previous = changelog_file.read_text()

entry = (
    f"## [{version}] - {date.today()}\n\n"
    f"- Automated {release_type} release.\n\n"
)

changelog_file.write_text(entry + previous)

print(f"New version: {version}")
