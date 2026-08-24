#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import quote


HEADER = """# Sikkerhetsfestival 2025 CTF
> Writeups and challenges resources for the Sikkerhetsfestival 2025 CTF


## Table of contents
"""


def directories(path: Path) -> list[Path]:
    return sorted(
        (entry for entry in path.iterdir() if entry.is_dir() and not entry.name.startswith(".")),
        key=lambda entry: entry.name.casefold(),
    )


def link(*parts: str) -> str:
    return "/".join(quote(part, safe="") for part in parts) + "/"


def generate_readme(writeups_dir: Path) -> str:
    categories = directories(writeups_dir)
    lines = [HEADER.rstrip()]

    for category in categories:
        lines.append(f"- [{category.name}](#{category.name.casefold().replace(' ', '-')})")

    lines.extend(("", "---", "", "## Writeups", ""))

    for category in categories:
        lines.append(f"### {category.name}")
        for challenge in directories(category):
            lines.append(
                f"- [{challenge.name}]({link('writeups', category.name, challenge.name)})"
            )
            for writeup in directories(challenge):
                lines.append(
                    f"  - [{writeup.name}]({link('writeups', category.name, challenge.name, writeup.name)})"
                )
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    Path("README.md").write_text(generate_readme(Path("writeups")), encoding="utf-8")


if __name__ == "__main__":
    main()