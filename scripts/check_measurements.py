"""Check ``hypergrammar.family`` against the sibling repositories it was read from.

The test suite cannot assume the siblings are checked out, so this is a script and
not a test. It exits 0 only when every name and orbit period matches. When a sibling
file is absent it says "NOT CHECKED" and exits 2: an unrun check is never a pass.

    python scripts/check_measurements.py [ROOT]

ROOT is the directory holding the sibling repositories (default: the parent of this one).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from hypergrammar import family  # noqa: E402


def declared(text: str, keyword: str, name: str) -> bool:
    return re.search(rf"^{keyword}\s+{re.escape(name)}\s*::", text, re.M) is not None


def orbit_depth(text: str, axiom: str, operation: str) -> int:
    """Count ``operation(`` in the body of the named axiom, comments removed."""
    body = re.search(rf"^axiom\s+{re.escape(axiom)}:\n((?:[ \t]+.*\n|\n)*)", text, re.M)
    if body is None:
        return -1
    code = "\n".join(line.split("--", 1)[0] for line in body.group(1).splitlines())
    return code.count(operation + "(")


def check(root: Path, signature) -> tuple[str, list[str]]:
    file_name, axiom = family.SOURCES[signature.domain]
    path = root / signature.domain / file_name
    if not path.is_file():
        return "NOT CHECKED", [f"{path} is absent"]
    text = path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    n = dict((p.role, name) for p, name in signature.names)
    wanted = [
        ("primitive", n["carrier"]), ("primitive", n["claim sort"]), ("primitive", n["constant"]),
        ("primitive", n["operation"]),
        ("opaque", n["relation 1"]), ("opaque", n["relation 2"]), ("opaque", n["relation 3"]),
    ]
    problems = [f"no declaration of {k} {name}" for k, name in wanted if not declared(text, k, name)]
    depth = orbit_depth(text, axiom, n["operation"])
    period = signature.constraints[0].period
    if depth != period:
        problems.append(f"axiom {axiom} applies {n['operation']} {depth} times, expected {period}")
    return ("FAIL" if problems else "PASS"), problems


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[2]
    worst = 0
    for signature in family.SIGNATURES:
        verdict, problems = check(root, signature)
        print(f"{verdict:12} {signature.domain}")
        for problem in problems:
            print(f"             {problem}")
        worst = max(worst, {"PASS": 0, "FAIL": 1, "NOT CHECKED": 2}[verdict])
    return worst


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
