#!/usr/bin/env python3
"""Check SkillHub repository-local references, metadata and external indexes.

Run generate_catalog.py --check separately for the generated catalog and
its directory/frontmatter invariants. Uses only the Python standard library.
"""
from __future__ import annotations

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
LINK = re.compile(r"\[[^\]\n]*\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+[\"'][^\n]*?[\"'])?\s*\)")
EXTERNAL_COUNT = re.compile(r"^\s*\u672c\u7c7b\u6536\u5f55\s*\*\*(\d+)\*\*\s*\u9879", re.M)
README_TOTAL = re.compile(r"\u5171\u6536\u5f55\s*\*\*(\d+)\s*\u9879\*\*")
README_ROW = re.compile(r"^\|[^\n]*?\|\s*\[[^\]\n]+\]\((external-skills/[^)]+\.md)\)\s*\|\s*(\d+)\s*\|\s*$", re.M)
SECTION_COUNT = re.compile(r"^##\s+.*?[\uff08(](\d+)[\uff09)]\s*$", re.M)
TABLE_DIVIDER = re.compile(r"^\s*\|(?:\s*:?-{3,}:?\s*\|)+\s*$")


def visible_markdown(text: str) -> str:
    """Exclude fenced code examples and inline code from Markdown link scans."""
    out = []
    fence = None
    for line in text.splitlines():
        marker = FENCE.match(line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
                out.append("")
                continue
            if token[0] == fence[0] and len(token) >= len(fence) and not line[marker.end():].strip():
                fence = None
                out.append("")
                continue
        if fence is None:
            out.append(re.sub(r"(`+).*?\1", "", line))
        else:
            out.append("")
    return "\n".join(out)


def relative_targets(path: Path, text: str) -> list[tuple[str, Path]]:
    targets = []
    for match in LINK.finditer(visible_markdown(text)):
        raw = match.group(1).strip("<>")
        parsed = urlsplit(raw)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        if parsed.path.startswith("/"):
            # Site-root URLs are not repository-relative paths.
            continue
        targets.append((raw, (path.parent / unquote(parsed.path)).resolve()))
    return targets


def metadata_errors(path: Path, text: str) -> list[str]:
    """Check SkillHub's simple, single-line interface metadata convention."""
    errors = []
    if not re.search(r"^interface:\s*$", text, re.M):
        return [f"{path}: missing interface mapping"]
    for field in ("display_name", "short_description"):
        matches = re.findall(rf"^  {field}:[ \t]*(.*?)\s*$", text, re.M)
        if len(matches) != 1:
            errors.append(f"{path}: expected one nonempty interface.{field}")
            continue
        value = matches[0].strip()
        if value[:1] in ('"', "'"):
            if len(value) < 2 or value[-1] != value[0]:
                errors.append(f"{path}: unbalanced quotes in {field}")
                continue
            value = value[1:-1].strip()
        if not value or value in {"null", "~"}:
            errors.append(f"{path}: empty interface.{field}")
        elif field == "short_description" and value.endswith((";", ",", ":", "\uFF1B", "\uFF0C", "\uFF1A", "\u3001")):
            errors.append(f"{path}: short_description ends with unfinished punctuation")
    return errors


def count_resource_rows(section: str) -> int:
    """Count table data rows after a header divider in a counted section."""
    in_table = False
    rows = 0
    for line in section.splitlines():
        if TABLE_DIVIDER.fullmatch(line):
            in_table = True
        elif in_table and line.lstrip().startswith("|"):
            rows += 1
        else:
            in_table = False
    return rows


def external_index_errors(root: Path) -> list[str]:
    errors = []
    declared = {}
    for path in sorted((root / "external-skills").glob("*.md")):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8-sig")
        match = EXTERNAL_COUNT.search(text)
        if not match:
            errors.append(f"{rel}: missing declared resource count")
            continue
        declared[rel] = int(match.group(1))
        counted = []
        for section in re.split(r"(?=^##\s+)", text, flags=re.M):
            header = SECTION_COUNT.match(section)
            if header:
                expected = int(header.group(1))
                actual = count_resource_rows(section)
                counted.append(actual)
                if expected != actual:
                    errors.append(f"{rel}: section {section.splitlines()[0]} has {actual} rows, expected {expected}")
        if not counted or sum(counted) != declared[rel]:
            errors.append(f"{rel}: declared {declared[rel]} resources, counted {sum(counted)}")

    readme = (root / "README.md").read_text(encoding="utf-8-sig")
    indexed = {}
    for rel, n in README_ROW.findall(readme):
        if rel in indexed:
            errors.append(f"README.md: duplicate external index row: {rel}")
        indexed[rel] = int(n)
    for rel in sorted(set(declared) - set(indexed)):
        errors.append(f"README.md: missing external index row: {rel}")
    for rel in sorted(set(indexed) - set(declared)):
        errors.append(f"README.md: unexpected external index row: {rel}")
    for rel in sorted(set(declared) & set(indexed)):
        if indexed[rel] != declared[rel]:
            errors.append(f"README.md: {rel} count {indexed[rel]}, expected {declared[rel]}")
    total = README_TOTAL.search(readme)
    if not total or int(total.group(1)) != sum(declared.values()):
        errors.append(f"README.md: external resource total must be {sum(declared.values())}")
    return errors


def check_repo(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    documents = [root / "README.md", root / "CATALOG.md", root / "config/AGENTS.md"]
    for directory in ("skills", "research", "external-skills"):
        documents.extend(sorted((root / directory).rglob("*.md")))
    targets_by_file = {}
    for path in documents:
        rel = path.relative_to(root).as_posix()
        if not path.is_file():
            errors.append(f"{rel}: missing required document")
            continue
        try:
            targets = relative_targets(path, path.read_text(encoding="utf-8-sig"))
        except (UnicodeError, ValueError) as exc:
            errors.append(f"{rel}: cannot read links: {exc}")
            continue
        targets_by_file[path] = {target for _, target in targets}
        for raw, target in targets:
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{rel}: invalid local link: {raw}")
    for entry in sorted((root / "skills").glob("*/*/SKILL.md")):
        directory = entry.parent
        rel = directory.relative_to(root)
        for ref in sorted((directory / "references").rglob("*.md")):
            if ref.resolve() not in targets_by_file.get(entry, set()):
                errors.append(f"{rel}/SKILL.md: unlinked reference {ref.relative_to(directory)}")
        research = root / "research" / rel.relative_to("skills") / "RESEARCH.md"
        if entry.resolve() not in targets_by_file.get(research, set()):
            errors.append(f"{research.relative_to(root)}: missing link to {rel}/SKILL.md")
        meta = directory / "agents/openai.yaml"
        if not meta.is_file():
            errors.append(f"{meta.relative_to(root)}: missing metadata")
        else:
            errors.extend(metadata_errors(meta.relative_to(root), meta.read_text(encoding="utf-8-sig")))
    if (root / "README.md").is_file():
        errors.extend(external_index_errors(root))
    return errors


def main() -> int:
    errors = check_repo(ROOT)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print(f"Validation failed: {len(errors)} issue(s).", file=sys.stderr)
        return 1
    print("Repository references, metadata and external indexes are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
