# File tools the agent uses instead of a vector database.
import re
from pathlib import Path

DOCS = Path(__file__).parent / "docs"


def list_files():
    """List the markdown files with their titles and number of lines."""
    result = []
    for f in sorted(DOCS.glob("*.md")):
        lines = f.read_text(encoding="utf-8").splitlines()
        title = lines[0].lstrip("# ") if lines else f.stem
        result.append({"file": f.name, "title": title, "lines": len(lines)})
    return result


def search_files(pattern, context=1):
    """Search all files for a regex pattern (case insensitive), like grep."""
    try:
        regex = re.compile(pattern, re.IGNORECASE)
    except re.error:
        regex = re.compile(re.escape(pattern), re.IGNORECASE)

    matches = []
    for f in sorted(DOCS.glob("*.md")):
        lines = f.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if regex.search(line):
                start, end = max(0, i - context), i + context + 1
                matches.append({"file": f.name, "line": i + 1, "text": "\n".join(lines[start:end])})
    return matches[:40]


def read_file(file, start=1, end=None):
    """Read a file, or lines start to end, with line numbers."""
    path = (DOCS / file).resolve()
    if path.parent != DOCS.resolve() or not path.exists():
        return f"File '{file}' not found. Use list_files to see the available files."
    lines = path.read_text(encoding="utf-8").splitlines()
    end = end or len(lines)
    return "\n".join(f"{n}: {lines[n - 1]}" for n in range(max(1, start), min(end, len(lines)) + 1))
