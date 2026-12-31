"""Advisory checks for Markdown topics and inline visual/local references."""
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
import re
import sys

FIELDS = ("title", "source_reference", "source_revision", "game_version", "last_verified")
INLINE_LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(\s*(?:<([^>\n]+)>|([^\s)]+))(?:\s+[\"'][^)\n]*[\"'])?\s*\)")
FENCE = re.compile(r"^\s{0,3}(\x60{3,}|~{3,})")

def check_file(root, file, topic=False):
    problems = []
    raw = file.read_text(encoding="utf-8-sig")
    rel = file.relative_to(root).as_posix()
    if topic:
        meta = re.match(r"\A---\s*\n([\s\S]*?)\n---(?:\s*\n|\Z)", raw)
        fields = {}
        if meta:
            for line in meta.group(1).splitlines():
                found = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
                if found:
                    fields[found.group(1)] = found.group(2).strip("\"'")
        for field in FIELDS:
            if not fields.get(field):
                problems.append(f"{rel}:1 — missing or empty topic metadata: {field}")
        if fields.get("last_verified", "").lower() == "pending":
            problems.append(f"{rel}:1 — topic verification is pending; confirm before release.")
        if fields.get("last_verified") and fields["last_verified"] != "pending":
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fields["last_verified"]):
                problems.append(f"{rel}:1 — last_verified should be an ISO date or pending.")
    opening = None
    for lineno, line in enumerate(raw.splitlines(), 1):
        marker = FENCE.match(line)
        if marker:
            fence = marker.group(1)
            if opening is None:
                opening = fence
            elif fence[0] == opening[0] and len(fence) >= len(opening):
                opening = None
            continue
        if opening:
            continue
        # Inline code is documentation text, not a link or asset.
        line = re.sub(r"\x60[^\x60]*\x60", "", line)
        for match in INLINE_LINK.finditer(line):
            image, label, angle, bare = match.groups()
            if image and not label.strip():
                problems.append(f"{rel}:{lineno} — instructional image has empty alternative text.")
            target = (angle or bare).strip()
            if not target or target.startswith(("#", "/")):
                continue
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            candidate = (file.parent / unquote(parsed.path)).resolve()
            if not candidate.is_relative_to(root.resolve()):
                problems.append(f"{rel}:{lineno} — relative reference leaves the repository: {target}")
            elif not candidate.exists():
                problems.append(f"{rel}:{lineno} — missing local reference: {target}")
    return problems

def self_test():
    with TemporaryDirectory() as path:
        root = Path(path)
        (root / "help").mkdir()
        page = root / "help" / "topic.md"
        page.write_text("---\ntitle: Line of battle\nsource_reference: Rules\nsource_revision: 2026-12-30\ngame_version: not-versioned\nlast_verified: 2026-12-31\n---\n\n# Line of battle\n\n![Formation](diagram.png)\n\n[Rules](../rules.md)\n\n", encoding="utf-8")
        (page.parent / "diagram.png").touch()
        (root / "rules.md").touch()
        assert not check_file(root, page, True)
        page.write_text("# Unverified\n\n![](missing.png)\n\n[Missing](../no.md)\n\n~~~markdown\n![Template](placeholder.png)\n~~~\n", encoding="utf-8")
        findings = check_file(root, page, True)
        assert any("missing or empty topic metadata" in x for x in findings)
        assert any("empty alternative text" in x for x in findings)
        assert any("missing.png" in x for x in findings)
        assert any("no.md" in x for x in findings)
        assert not any("placeholder.png" in x for x in findings)
    print("Documentation QA self-test passed.")

def main():
    root = Path.cwd().resolve()
    help_dir = root / "help"
    topics = sorted(help_dir.rglob("*.md"))
    process_docs = sorted((root / "Documentation").rglob("*.md"))
    print("# Topic and visual-reference QA\n")
    print(f"Checked {len(topics)} help topics and {len(process_docs)} process documents.\n")
    if not topics:
        print("No help topics exist yet. Topic-specific validation begins when Markdown topics are added.\n")
    findings = []
    for file in topics:
        findings.extend(check_file(root, file, topic=True))
    for file in process_docs:
        findings.extend(check_file(root, file))
    if findings:
        for finding in findings:
            print("- " + finding)
    else:
        print("No findings.")
    print("\nScope: metadata and inline relative Markdown links/images only. Manual review is required for visual meaning, historical or gameplay accuracy, reference-style links, rendered anchors, and framework-specific content.")
    return 1 if findings else 0

if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        sys.exit(main())
