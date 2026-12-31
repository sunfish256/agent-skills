"""Copy local skill folders without executing their contents."""

import argparse
from pathlib import Path
import re
import shutil
import stat


def reject_link(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return
    if stat.S_ISLNK(info.st_mode) or (
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    ):
        raise ValueError(f"Links and junctions are unsupported: {path}")


def check_tree(folder):
    for item in folder.iterdir():
        reject_link(item)
        if item.is_dir():
            check_tree(item)
        elif not item.is_file():
            raise ValueError(f"Expected an ordinary file: {item}")


def plan(args):
    source = Path(__file__).absolute().parent / "skills"
    dest = args.dest.expanduser()
    if ".." in dest.parts:
        raise ValueError("Specify a destination without '..'")
    dest = dest.absolute()
    for path in (source, dest):
        for part in (*reversed(path.parents), path):
            reject_link(part)
    if dest.is_relative_to(source) or (dest.exists() and not dest.is_dir()):
        raise ValueError(f"Choose a destination directory outside {source}")

    names = sorted(p.name for p in source.iterdir()) if args.all else args.names
    if not names or len(set(names)) != len(names):
        raise ValueError("Select one or more distinct skills")
    for name in names:
        if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ValueError(f"Invalid skill name: {name!r}")
        folder, target = source / name, dest / name
        reject_link(folder)
        if not folder.is_dir():
            raise ValueError(f"Unknown skill: {name}")
        check_tree(folder)
        if not (folder / "SKILL.md").is_file():
            raise ValueError(f"Missing SKILL.md in {folder}")
        reject_link(target)
        if target.exists():
            raise ValueError(f"Already exists: {target}. Choose another destination.")
        yield folder, target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="Skill names to install")
    parser.add_argument("--all", action="store_true", help="Install all skills")
    parser.add_argument("--dest", type=Path, default=Path("~/.agents/skills"),
                        help="Parent directory for skills (default: ~/.agents/skills)")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    args = parser.parse_args()
    if args.all == bool(args.names):
        parser.error("Specify either --all or one or more skill names")
    try:
        # Check every requested skill before creating any directories.
        for folder, target in list(plan(args)):
            if not args.dry_run:
                shutil.copytree(folder, target)
            print("Would install" if args.dry_run else "Installed", target)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
