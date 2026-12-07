#!/usr/bin/env python3
"""Rebuild the generated files, then run every repository check in order.

Usage:
  python3 tools/check_all.py          # rebuild, validate, unit tests, git diff --check
  python3 tools/check_all.py --check  # same, but fail instead of rewriting stale copies (CI)

Each step's outcome is printed; the exit status is nonzero if any step failed.
Without --check, it then lists generated files that differ from the last commit,
so they are committed together with the sources that produced them.
Standard library only.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))


def generated_paths() -> list[Path]:
    """Files written only by the generators: whole-file shared copies and link/ pages.

    SKILL.md and README.md are left out: they are also edited by hand.
    """
    import build_link_editions
    import sync_shared

    copies = [sync_shared.SKILLS / target
              for targets in sync_shared.FILES.values() for target in targets]
    return sorted(set(copies) | set(build_link_editions.generated_pages())
                  | set(build_link_editions.OUT.rglob("*.md")))


def uncommitted(paths: list[Path], root: Path = ROOT) -> list[str]:
    """Paths among `paths` that differ from HEAD, are untracked or were deleted."""
    if not paths:
        return []
    rel = [str(p.relative_to(root)) for p in paths]
    result = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "--", *rel],
                            cwd=root, capture_output=True, text=True)
    if result.returncode != 0:
        return []
    return sorted(line[3:] for line in result.stdout.splitlines() if line.strip())


def steps(check_only: bool) -> list[tuple[str, list[str]]]:
    build = [sys.executable, "tools/build_all.py"] + (["--check"] if check_only else [])
    return [
        ("build generated files" if not check_only else "generated files up to date", build),
        ("structural validation", [sys.executable, "tests/validate_skills.py"]),
        ("unit tests", [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-q"]),
        ("whitespace", ["git", "diff", "--check"]),
    ]


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    check_only = "--check" in args
    failed = []
    for name, cmd in steps(check_only):
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        ok = result.returncode == 0
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
        if not ok:
            failed.append(name)
            print((result.stdout + result.stderr).rstrip()[-4000:])
    print("All checks passed." if not failed else f"Failed: {', '.join(failed)}")
    if not check_only:
        pending = uncommitted(generated_paths())
        if pending:
            print(f"NOTE  {len(pending)} generated file(s) differ from the last commit; "
                  "commit them with their sources, or CI's --check fails:")
            print("\n".join(f"  {path}" for path in pending))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
