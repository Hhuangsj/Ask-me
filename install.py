"""Copy selected skill directories into an explicit destination without merging."""
import argparse
import shutil
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "skills"
    available = {p.name: p for p in source.iterdir() if (p / "SKILL.md").is_file()}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="Skill root for your client")
    parser.add_argument("names", nargs="*", help="Default: ask-me. Use all for every skill.")
    args = parser.parse_args()
    root = args.destination.expanduser().resolve()
    if source == root or source in root.parents:
        parser.error("Choose a destination outside the source tree.")
    names = args.names or ["ask-me"]
    if names == ["all"]:
        names = sorted(available)
    for name in dict.fromkeys(names):
        if name not in available:
            parser.error(f"Unknown skill: {name}")
        target = root / name
        if target.exists() or target.is_symlink():
            parser.error(f"Already exists: {target}")
    for name in dict.fromkeys(names):
        shutil.copytree(available[name], root / name)
        print(f"Installed {name}")


if __name__ == "__main__":
    main()
