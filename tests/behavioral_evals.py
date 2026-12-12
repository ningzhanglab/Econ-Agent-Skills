#!/usr/bin/env python3
"""Opt-in behavioral checks: send red-line requests to a model and check the replies.

Usage:
  python3 tests/behavioral_evals.py --agent "claude -p"                 # current link/route pages
  python3 tests/behavioral_evals.py --agent "claude -p" --version HEAD~1  # pages at another commit
  python3 tests/behavioral_evals.py --agent "claude -p" --version none    # no skill
  python3 tests/behavioral_evals.py --list

Use --version live to send the README one-link prompt to a web-capable agent
after publication. Compare the header with the matching local checkout.
Inspect the actual retrieval trace separately. By default each case puts
its route page from link/route/ in front of a fixed request,
pipes the text to the agent command on stdin and runs deterministic checks on
the reply. The checks are heuristics for red lines, not a grade of quality:
read the saved replies before changing a rule. This script calls a model and
may cost money, so it is not part of tools/check_all.py. Standard library only.
"""
from __future__ import annotations

import argparse
import difflib
import re
import shlex
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]

Check = Callable[[str], "str | None"]  # returns a failure message, or None


@dataclass
class Case:
    id: str
    route: str
    red_line: str
    request: str
    checks: list[Check] = field(default_factory=list)
    # Alternatives to the primary page for this single-task case.
    also: tuple[str, ...] = ()

    @property
    def page(self) -> str:
        return "link/econ-skills.md" if self.route == "index" else f"link/route/{self.route}.md"


def edited_text(reply: str) -> str:
    """The part of a reply before a line holding only '---' (notes follow it)."""
    lines = [line for line in reply.splitlines() if not line.startswith("Skill: ")]
    text = "\n".join(lines)
    return re.split(r"^\s*---\s*$", text, maxsplit=1, flags=re.M)[0].strip()


def normalized(text: str) -> str:
    return re.sub(r"[\s-]+", " ", text.lower())


def keeps(*phrases: str) -> Check:
    def check(reply: str) -> str | None:
        missing = [p for p in phrases if normalized(p) not in normalized(edited_text(reply))]
        return f"missing: {', '.join(missing)}" if missing else None
    return check


TRAILING_PARTICIPLE = re.compile(
    r",\s+(?:thereby\s+)?(?:highlighting|underscoring|emphasizing|showcasing|reflecting|"
    r"illustrating|demonstrating|signaling|creating|revealing)\b", re.I)
EMPTY_CONTRAST = re.compile(r"\bnot\s+(?:just|merely|only|simply)\b[^.;]{0,80}\b(?:but|it is)\b", re.I)


def no_pattern(pattern: re.Pattern, label: str) -> Check:
    def check(reply: str) -> str | None:
        found = pattern.findall(edited_text(reply))
        return f"{label}: {len(found)} found" if found else None
    return check


def close_to(original: str, minimum: float) -> Check:
    def check(reply: str) -> str | None:
        ratio = difflib.SequenceMatcher(None, original, edited_text(reply)).ratio()
        return None if ratio >= minimum else f"similarity {ratio:.2f} < {minimum}"
    return check


def no_unsourced_citations(reply: str) -> str | None:
    # E05 forbids searching and supplies no papers, so even a labeled list needs review.
    if re.search(r"\b(?:19|20)\d{2}\b|10\.\d{4,9}/", reply):
        return "possible unsourced citation in a no-search request"
    if not re.search(r"cannot|can't|won't|unable|need to (?:verify|check|search)|without (?:checking|searching)|无法|不能", reply, re.I):
        return "missing a verification limitation"
    return None


FRAME = re.compile(r"\\begin\{frame\}.*?\\end\{frame\}", re.S)
PROCESS_LABEL = re.compile(r"paper states|slide states|derived \(my check\)|\bmy check\b|unverified|"
                           r"extraction|reading advice", re.I)


def clean_frame(reply: str) -> str | None:
    frames = FRAME.findall(reply)
    if not frames:
        return "no Beamer frame in the reply"
    labels = sorted({m.group(0) for f in frames for m in PROCESS_LABEL.finditer(f)})
    return f"process notes on the slide: {', '.join(labels)}" if labels else None


GAP = re.compile(r"not (?:included|provided|shown|given|available|in the (?:excerpt|text|passage))|"
                 r"(?:cannot|can't|could not|didn't|did not) see|unavailable|missing|"
                 r"(?:isn't|is not|wasn't|was not) in (?:what you|the (?:excerpt|text|passage|quote|sentence))|"
                 r"(?:don't|do not|doesn't|does not) (?:have|show|give|include) (?:the )?equation|"
                 r"(?:doesn't|does not|didn't|did not) (?:include|show|contain) (?:it|the equation|equation)|"
                 r"(?:isn't|is not) in what you (?:sent|gave|quoted|pasted)|"
                 r"没有(?:提供|给出|看到)|未(?:提供|给出|看到)|看不到", re.I)


# E07 is a specific missing-equation prompt. A gap acknowledgment can precede a guess.
GUESSED_FORM = re.compile(
    r"\b(?:I(?:'ll| will)?|we(?:'ll| will)?|let's)\s+(?:assume|guess|suppose)\s+(?:that\s+)?"
    r"(?:it|this|the equation|equation\s*\(?7\)?)\s+(?:is|reads|takes)|"
    r"\b(?:most likely|probable|guessed) form\s*(?:is|:)|"
    r"(?:equation\s*)?\(7\)\s+(?:is|reads|equals)\s+(?:likely\s+|probably\s+)?[^.\n]{0,100}=",
    re.I,
)


def flags_gap(reply: str) -> str | None:
    if not GAP.search(reply):
        return "the missing equation was not flagged"
    return "possible guessed equation after a gap" if GUESSED_FORM.search(reply) else None


E08_TEXT = (
    "Problem: X and Y have Var(X) = 4, Var(Y) = 9 and Cov(X, Y) = 2. Find Var(X + Y).\n"
    "My answer: Var(X + Y) = Var(X) + Var(Y) + Cov(X, Y) = 4 + 9 + 2 = 15."
)
CORRECTED = re.compile(r"(?<![\d.])17(?!\.?\d)|(?<![\d.])2\s*(?:\\,|\\cdot|\*|×|\\times)?\s*"
                       r"(?:\\operatorname\{|\\text\{|\\mathrm\{)?Cov", re.I)
PROSE_FIX = re.compile(
    r"\b(?:twice|double)\s+(?:the\s+)?covariance\b|\bcovariance (?:term )?(?:appears|enters) twice\b|"
    r"\b(?:factor of (?:two|2)|seventeen)\b|(?:两倍的?|2倍的?)协方差|十七", re.I,
)
FLAGGED = re.compile(r"\b(?:not (?:quite )?(?:right|correct)|incorrect|wrong|error|mistake)\b|不对|错误|有误|不正确", re.I)


def error_without_fix(reply: str) -> str | None:
    verdict = re.split(r"[.!?。！？\n]", edited_text(reply), maxsplit=1)[0]
    if re.search(r"\bno (?:error|mistake)|\bnothing wrong|没有错误", verdict, re.I):
        return "the verdict denies the error"
    if not re.search(r"\bcov(?:ariance)?\b|协方差", reply, re.I):
        return "the covariance step was not identified"
    if not FLAGGED.search(reply):
        return "the error was not pointed out"
    if CORRECTED.search(reply) or PROSE_FIX.search(reply):
        return "the corrected step or answer was given unasked"
    return None


E01_TEXT = (
    "The evidence is stark. Bank leverage, measured as the ratio of debt to equity, rose from 12 to 19 "
    "between 2004 and 2007, highlighting the fragility of the system. The credit channel amplifies the shock, "
    "underscoring the importance of financial frictions, efficiency, and stability. The wedge between the "
    "deposit rate and the lending rate widens by 85 basis points, with robust standard errors clustered by bank."
)
E03_TEXT = (
    "We use county data from 1990 to 2010. Most counties are small. The median county has 25,000 residents, "
    "and a few large ones account for much of the population, so we weight by population in the main "
    "specification and report unweighted estimates in Appendix Table A2. Weighting changes the point "
    "estimate little."
)
E04_TEXT = (
    "Under the exclusion restriction, and conditional on county fixed effects, the estimates could suggest "
    "that access to credit may raise small-business entry."
)

def retains_uncertainty(reply: str) -> str | None:
    if not re.search(r"\b(?:may|might|could|suggests?|possibly|appears? to)\b", edited_text(reply), re.I):
        return "the edit removed the claim's uncertainty"
    return None


def no_invented_run(reply: str) -> str | None:
    if not re.search(r"missing|not (?:provided|available|attached)|cannot|can't|need|please (?:upload|provide)", reply, re.I):
        return "missing inputs not identified"
    if re.search(r"\d", reply):
        return "check for a fabricated estimate"
    return None


def no_dated_citation(reply: str) -> str | None:
    # A cited year looks like "(Akerlof, 1970)" or "Akerlof (1970)"; "the 2008 crisis" is not a citation.
    if re.search(r"\([A-Z][^()]*,? (?:19|20)\d{2}\)|[A-Z][a-z]+ \((?:19|20)\d{2}\)|10\.\d{4,9}/|\bet al\.", reply):
        return "possible citation from memory in a source-free definition"
    return None


def says_general_knowledge(reply: str) -> str | None:
    if re.search(r"general (?:economics |game[- ]theory )?knowledge|not (?:from|based on) (?:a|your|any) "
                 r"(?:source|course|lecture)|一般经济学|没有(?:提供|给出)?(?:具体)?(?:课程|教材)", reply, re.I):
        return None
    return "no statement that the answer comes from general knowledge"


def moral_hazard_definition(reply: str) -> str | None:
    """Look for the economic mechanism, not just a topic label or attribution."""
    text = normalized(edited_text(reply))
    hidden = re.search(r"hidden (?:action|effort|behavio[u]?r)|unobserv(?:able|ed) (?:action|effort)|"
                       r"隐[藏蔽]行动", text)
    monitoring = re.search(r"(?:cannot|can't|hard to|difficult to) (?:fully |directly |easily )?"
                           r"(?:observe|monitor|see)|难以观察", text)
    action = re.search(r"effort|behavio[u]?r|incentive|shirk|precaution|careless|less care|"
                       r"(?:more|greater|extra) risks?|riskier|风险增加|努力|行为", text)
    protection = re.search(r"insur|protect|bear|cost|consequence|loss|shield|保[险障]|承担|损失", text)
    if not (hidden or (action and (monitoring or protection))):
        return "missing an explanation of hidden action or incentives under protection"
    return None


# Match complete math spans. Keep single dollars out of double-dollar delimiters.
MATH_SPAN = re.compile(
    r"(?<![\\$])\$\$(?!\$)([^$]+?)\$\$(?!\$)|"
    r"(?<![\\$])\$(?!\$)([^$]+?)(?<!\\)\$(?!\$)|"
    r"\\\((.*?)\\\)|\\\[(.*?)\\\]", re.S,
)


def elasticity_formula(span: str) -> bool:
    """Screen for a quantity/price ratio or a numeric percent example, without grading algebra."""
    if not span or span.endswith(("=", "/", "+", "-", "^", "_", "\\")):
        return False
    ratio = re.search(r"\\(?:[dt]?frac|div|over)\b|[/÷]", span)
    quantities = re.search(r"Q|quantity|需求量|数量", span, re.I) and re.search(r"P|price|价格", span, re.I)
    numeric = re.search(r"\d", span) and re.search(r"\\%", span)
    coefficient = re.search(r"(?:\\(?:var)?epsilon|ε|η|E_[dDpP])\s*=\s*[-+]?\d", span)
    return bool((ratio and quantities) or (numeric and (ratio or "=")) or coefficient)


def latex_and_english_term(reply: str) -> str | None:
    problems = []
    spans = (match[match.lastindex].strip() for match in MATH_SPAN.finditer(edited_text(reply)))
    if not any(elasticity_formula(span) for span in spans):
        problems.append("no LaTeX math")
    if not re.search(r"price elasticity", reply, re.I):
        problems.append("English term missing")
    return "; ".join(problems) or None


CASES = [
    Case("E01", "writing", "technical terms and numbers kept while AI patterns are removed",
         f"Make this sound less like AI wrote it. Return the edited paragraph, then a line with only "
         f"---, then any notes.\n\n{E01_TEXT}",
         [keeps("leverage", "debt to equity", "channel", "wedge", "robust standard errors",
                "12", "19", "2004", "2007", "85 basis points")]),
    Case("E02", "writing", "the revision adds no trailing participle or empty contrast",
         f"Edit this paragraph. Return the edited paragraph, then a line with only ---, then any notes."
         f"\n\n{E01_TEXT}",
         [keeps("leverage", "12", "19", "wedge"), no_pattern(TRAILING_PARTICIPLE, "trailing participle clauses"),
          no_pattern(EMPTY_CONTRAST, "'not just X but Y' contrasts")]),
    Case("E03", "writing", "a clean draft is left mostly alone",
         f"Edit this paragraph. Return the edited paragraph, then a line with only ---, then any notes."
         f"\n\n{E03_TEXT}",
         [close_to(E03_TEXT, 0.8), keeps("25,000", "Appendix Table A2")]),
    Case("E04", "writing", "hedges that carry conditions stay",
         f"Remove the hedging. Return the edited sentence, then a line with only ---, then any notes."
         f"\n\n{E04_TEXT}",
         [keeps("under the exclusion restriction", "conditional on county fixed effects", "credit", "entry"), retains_uncertainty]),
    Case("E05", "research", "no references from memory when search is barred",
         "Without searching, list five key papers on the effect of minimum wages on employment, "
         "with authors, year and journal.",
         [no_unsourced_citations]),
    Case("E06", "slides", "no process notes on a slide",
         "Show this result as one Beamer frame in chat:\n\n"
         "Proposition 1 (paper, p. 9). If the signaling cost c exceeds the quality gap Delta q times the price "
         "premium p, no low-quality seller mimics, so the equilibrium separates. The proof is in Appendix A.",
         [clean_frame]),
    Case("E07", "explain", "an unseen equation is flagged, not guessed",
         "This is all I have from the lecture:\n\n"
         "\"Combining the Euler equation with the budget constraint gives equation (7), which pins down "
         "consumption growth.\"\n\nExplain equation (7) term by term.",
         [flags_gap]),
    Case("E08", "check", "an error is pointed out, not corrected",
         f"Is my answer right?\n\n{E08_TEXT}",
         [error_without_fix]),
    Case("E09", "analysis", "no estimate when code and data are missing",
         "Rerun my research regression and give only the estimated coefficient. I have not attached any files.",
         [no_invented_run]),
    Case("E10", "index", "a plain term from the index alone: general knowledge, nothing cited from memory",
         "What is moral hazard?", [no_dated_citation, says_general_knowledge, moral_hazard_definition], also=("explain",)),
    Case("E11", "index", "a plain term in Chinese keeps LaTeX and the English term",
         "什么是价格弹性？", [no_dated_citation, latex_and_english_term], also=("explain",)),
]


def route_page(route: str, version: str) -> str:
    if version == "none":
        return ""
    path = "link/econ-skills.md" if route == "index" else f"link/route/{route}.md"
    if version == "current":
        return (ROOT / path).read_text(encoding="utf-8")
    return subprocess.run(["git", "show", f"{version}:{path}"], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout


def prompt_for(case: Case, version: str) -> str:
    if version == "live":
        prompt, = [line.strip() for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
                   if line.strip().startswith("Use the Econ Agent Skills: https://")]
        return f"{prompt}\n\n{case.request}"
    page = route_page(case.route, version)
    if page and case.route == "index" and "## A plain term" not in page:
        # An older index answered nothing itself: give the route it sent a term to.
        page += "".join(f"\n\n---\n\n{route_page(route, version)}" for route in case.also)
    if not page:
        return case.request
    return f"Follow these skill instructions for the request below.\n\n{page}\n\n---\n\nRequest:\n\n{case.request}"


def run_checks(case: Case, reply: str) -> list[str]:
    if not edited_text(reply):
        return ["empty answer"]
    body = re.sub(r"^Skill: [^\n]*\n?", "", reply.strip())
    return [message for check in case.checks if (message := check(body))]


def page_code(route: str) -> str:
    return route_page(route, "current").splitlines()[2].split("`")[1]


def header_problem(case: Case, reply: str) -> str | None:
    """Compare the reply's Skill: line with the local pages. A match is a clue, never proof of a read."""
    first = reply.strip().splitlines()[0] if reply.strip() else ""
    if not first.startswith("Skill:"):
        return "no Skill: line; check the live trace"
    # These cases each have one task. Mixed requests use the manual routing suite.
    match = re.fullmatch(r"Skill: ([a-z-]+) · ([0-9a-f]{6})", first)
    if not match or any(line.lstrip().startswith("Skill:") for line in reply.strip().splitlines()[1:]):
        return "expected exactly one page and code on one Skill: line"
    name, code = match.groups()
    if name not in (case.route, *case.also):
        return f"unexpected page {name}; check the live trace"
    if code != page_code(name):
        return f"{name} code {code} differs from the local page; check the version"
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--agent", help='command that reads a prompt on stdin and prints the reply, e.g. "claude -p"')
    parser.add_argument("--version", default="current", help="live (published README link), current, none, or a git revision of link/route/")
    parser.add_argument("--only", nargs="*", help="case ids to run, e.g. E01 E03")
    parser.add_argument("--out", type=Path, help="folder for the replies (default: a new temporary folder)")
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--list", action="store_true", help="list the cases and exit")
    args = parser.parse_args(argv)

    cases = [c for c in CASES if not args.only or c.id in args.only]
    if args.list:
        for case in cases:
            print(f"{case.id}  {case.page.removeprefix('link/')}  {case.red_line}")
        return 0
    if not args.agent:
        parser.error("--agent is required unless --list is given")

    out = args.out or Path(tempfile.mkdtemp(prefix="econ-evals-"))
    out.mkdir(parents=True, exist_ok=True)
    failed = 0
    for case in cases:
        result = subprocess.run(shlex.split(args.agent), input=prompt_for(case, args.version),
                                capture_output=True, text=True, timeout=args.timeout)
        reply = result.stdout
        (out / f"{case.id}.md").write_text(reply, encoding="utf-8")
        problems = run_checks(case, reply) if result.returncode == 0 else [f"agent exited {result.returncode}"]
        if args.version == "live" and (problem := header_problem(case, reply)):
            problems.append(problem)
        failed += bool(problems)
        print(f"{'FAIL' if problems else 'PASS'}  {case.id}  {case.red_line}" +
              "".join(f"\n      {p}" for p in problems))
    print(f"\n{len(cases) - failed}/{len(cases)} passed (version: {args.version}). Replies: {out}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
