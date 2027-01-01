"""Check the root README's simple relative links and 15 assignment rows.

This is a narrow checker for this repository's Markdown conventions, not a
general Markdown parser. It does not open linked file contents or use a network.
"""
import re
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\n]+)\)")
ROW = re.compile(r"^\|\s*(\d+)\s*\|", re.MULTILINE)


def exact_file(root, target):
    """Reject unsafe relative paths and require exact case on every platform."""
    try:
        parsed = urlsplit(target)
    except ValueError:
        return False
    path = unquote(parsed.path)
    # These index links identify whole local files, not URLs with unchecked
    # query strings, fragments or controls silently removed by urlsplit.
    if (parsed.scheme or parsed.netloc or "?" in target or "#" in target
            or not path or "\\" in path
            or any(unicodedata.category(c) in {"Cc", "Cf"} for c in target + path)):
        return False
    relative = PurePosixPath(path)
    if relative.is_absolute() or ".." in relative.parts:
        return False
    current = root
    for part in relative.parts:
        if not current.is_dir() or part not in {child.name for child in current.iterdir()}:
            return False
        current = current / part
        if current.is_symlink():
            return False
    return current.is_file()


def inspect_index(root, text):
    if "## Assignment index\n" not in text:
        return ["Assignment index heading missing"], 0
    section = text.split("## Assignment index\n", 1)[1].split("\n## ", 1)[0]
    rows = [line for line in section.splitlines() if ROW.match(line)]
    errors = []
    if [int(ROW.match(line).group(1)) for line in rows] != list(range(1, 16)):
        errors.append("Assignment rows must contain 1 through 15 once, in order")
    link_count = 0
    for line in rows:
        number = int(ROW.match(line).group(1))
        cells = line.strip().split("|")
        if len(cells) != 6 or cells[0] or cells[-1]:
            errors.append(f"Assignment {number}: expected four table columns")
            continue
        _, _, topic, guide, examples, _ = cells
        guide_links = LINK.findall(guide)
        example_links = LINK.findall(examples)
        if not topic.strip() or LINK.search(topic):
            errors.append(f"Assignment {number}: topic must be plain text")
        if len(guide_links) != 1 or not example_links:
            errors.append(f"Assignment {number} must have a guide and at least one example")
        if guide_links and not guide_links[0].lower().endswith("/readme.md"):
            errors.append(f"Assignment {number}: first link must be the assignment guide")
        prefix = f"Assignment_{number:02d}/"
        seen_paths = set()
        for is_example, target in ([(False, target) for target in guide_links] +
                                   [(True, target) for target in example_links]):
            link_count += 1
            try:
                link_path = unquote(urlsplit(target).path)
            except ValueError:
                errors.append(f"Assignment {number}: malformed link target")
                continue
            if not link_path.startswith(prefix):
                errors.append(f"Assignment {number}: link points outside {prefix}")
            elif not exact_file(root, target):
                errors.append(f"Assignment {number}: missing or non-exact local file {target}")
            # A repeated guide, unrelated notes file or repeated spelling of
            # the same example is not another example. Normalize URL escapes
            # and dot segments only for identity, not for case checking.
            relative = PurePosixPath(link_path)
            if relative in seen_paths:
                errors.append(f"Assignment {number}: duplicate guide or example link")
            seen_paths.add(relative)
            if is_example and relative.suffix.lower() not in {".html", ".txt"}:
                errors.append(f"Assignment {number}: example must be HTML or terminal-output text")
    return errors, link_count


def main():
    errors, count = inspect_index(ROOT, (ROOT / "README.md").read_text(encoding="utf-8"))
    for error in errors:
        print("FAIL:", error)
    if not errors:
        print(f"PASS: 15 assignment rows and {count} local index links")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
