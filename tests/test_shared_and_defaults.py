"""Checks for the v2 layout: shared text is in sync, every skill has the same
shape, and the preferences the user asked for are still stated."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
sys.path.insert(0, str(ROOT / "tools"))
import sync_shared  # noqa: E402

# Preferences the user asked for (see CHANGELOG.md, "Requested by the user"),
# and the defaults that predate v2. Each is a short phrase that must stay in
# the named file; edit the phrase here when the preference itself changes.
PREFERENCES = {
    "econ-learn/SKILL.md": [
        "all math in LaTeX from the first answer, even a single symbol",
        "欧拉方程 (Euler equation)",
        "Create a file only when the user asks for one",
        "one `<Topic>_Agent_Outputs/` folder",
        "is written in English unless the user asks for another language",
        "even one named a little differently, reuse it",
        "no minimum and no maximum number of figures",
        "never translate variable names or equation labels",
        "The first one or two sentences answer the question asked",
        "economic meaning in plain words",
        "[notes template](templates/simple-notes.tex)",
    ],
    "econ-learn/tasks/check.md": [
        "**Errors, not corrections.**",
        "Do not write the corrected step, the right answer or a replacement solution until the student asks",
        "the answer held back until the student answers or asks",
        "Never withhold an answer the student requested",
    ],
    "econ-learn/tasks/study.md": [
        "new to the topic but with the course's prerequisites",
        "Think through the storyline",
        "a proof starts from the assumptions it uses",
        "in whatever form suits the material",
        "The guarantees decide what is said, not how it is taught",
        "Prefer one the course already uses",
        "pose the guide's question about it in concrete terms",
        "Label by layout, explained once",
        "the text uses the corrected form, marked",
        "Switch only when it lacks a feature the chapter needs",
        "Depth: the big idea first",
        "Do not compress to save space",
        "the idea of a proof is part of the big idea",
        "Use figures, tables and worked examples generously",
        "Simplify the wording, never the result",
        "Skip a part that does not fit",
        "No chapter opens with a formula or a theorem",
        "the default for a written exam review",
        "a marked derivation box right after the step",
        "not a summary, an overview or a glossary",
        "a sequence of steps with connecting parts",
        "Problem, idea, worked example, picture, formula",
        "Define every term and symbol at first use",
        "**Between steps,** a connecting passage",
        "natural as in a good lecture",
        "Place each figure beside its explanation",
        "A step is a core idea on the storyline, not every term",
        "make the reader understand, not to write a book",
        "no upper limit, for a lecture or a whole course",
        "The same procedure scales; only the amount per step changes",
        "one connected guide, usually one chapter per lecture",
        "Do not repeat a roadmap box at the start of each chapter",
        "Everything below is a habit, not a checklist",
        "A chapter with no correction has no Notes check",
        "the steps posed as questions",
    ],
    "econ-learn/tasks/deliver-file.md": [
        "a matching editable `.tex` and compiled `.pdf`",
        "use or create one `<Topic>_Agent_Outputs/`",
        "Reuse an existing folder for that topic",
    ],
    "econ-learn/tasks/learning-log.md": ["Default is on demand, not continuous"],
    "econ-present/SKILL.md": [
        "Default to a PhD seminar audience",
        "no default length or slide count",
        "Beamer, 16:9",
        "no running header and a bottom-right frame counter showing the current frame and total",
        "center the figure and left-align the explanatory sentence below it by default",
        "so the PDF has one page per slide",
        "use the [navy template](templates/navy-slides.tex)",
        "[simple template](templates/simple-slides.tex)",
        "[classic template](templates/classic-slides.tex)",
        "these two styles are available, under the same at-most-once rule",
        "a content file (`_content.md`), speaker notes, a handout version",
        "[handout template](templates/simple-handout.tex)",
        "at most once in a conversation",
        "Every title has the form \"Topic: point\"",
        "written exactly the same on every slide of that section",
        "Appendix slides share the title \"Appendix\" and carry a subtitle",
        "title it \"Outline\", not \"Roadmap\"",
        "A Discussion slide, only on request",
        "Reorder the source when it makes the argument easier to understand",
        "The opening may show the key finding",
        "There is no fixed bullet count",
        "a short paragraph of two or three sentences",
        "use standard displayed equations by default",
        r"Avoid `\boxed{}` and decorative equation containers",
        r"Use `\alert{}` sparingly when mathematical emphasis is necessary",
        "Usually use at most two displayed equations",
        "Keep the main derivation steps in the talk. Put the full derivation or necessary supporting details in the Appendix.",
        "one click from the main slide it supports and one click back",
        "Leave a reused original without a source line when presenting its own paper",
        "Redrawn from [figure number or page]",
        "A deck is a talk, not a summary of the paper",
        "Include a dedicated **Related Literature** slide for a research paper presentation unless the talk is very short or the user requests otherwise",
        "Group the literature by research question or mechanism",
        "what its incremental contribution is",
        "independently verified through `econ-research`",
        "never list papers, years or journals from memory",
    ],
    "econ-learn/tasks/solve.md": [
        "the reusable method in one or two lines",
        "same notation + the same or an equivalent valid Slide method + sufficient steps",
        "Plain wording",
        "hand the written text to `econ-write`",
        "the assignment's own instructions decide its format, filename and attachments",
        "the solution, with its own caveats",
        "reported in chat, not in the submission",
        "A TeX file starts from the skill's [notes template](../templates/simple-notes.tex)",
        "Concepts from outside the course are named in chat",
    ],
    "econ-write/SKILL.md": [
        "Terminology stays exactly as written",
        "The draft keeps its own language and form",
        "[report template](templates/simple-report.tex)",
        "Keep a copy of the previous version unless the user says to overwrite it",
        "remind the user once",
    ],
    "econ-research/SKILL.md": [
        "No reference from memory",
        "about the last five years",
        "never rewrite an entry already there",
        "never send the user's name, email or project details to a search service",
    ],
}


class SharedText(unittest.TestCase):
    def test_copies_match_shared(self):
        for target, wanted in sync_shared.planned():
            self.assertTrue(target.is_file(), target)
            self.assertEqual(target.read_bytes(), wanted, f"{target.relative_to(ROOT)}: run python tools/sync_shared.py")

    def test_every_skill_has_the_same_shape(self):
        guarantees = (ROOT / "shared/guarantees.md").read_text(encoding="utf-8").strip()
        defaults = (ROOT / "shared/defaults.md").read_text(encoding="utf-8").strip()
        for skill_md in sorted(SKILLS.glob("*/SKILL.md")):
            text = skill_md.read_text(encoding="utf-8")
            name = skill_md.parent.name
            for heading in ("## Mission", "## Guarantees", "## Defaults"):
                self.assertIn(heading, text, name)
            self.assertIn(guarantees, text, name)
            self.assertIn(defaults, text, name)
            self.assertLess(text.index("## Guarantees"), text.index("## Defaults"), name)
            self.assertFalse((skill_md.parent / "references").exists(), f"{name}: use tasks/ and guides/")

    def test_no_skill_links_to_shared(self):
        for doc in SKILLS.rglob("*.md"):
            self.assertNotIn("shared/", doc.read_text(encoding="utf-8").replace("<!-- shared:", "").replace("<!-- /shared:", ""), doc)


class Preferences(unittest.TestCase):
    def test_no_file_is_listed_twice(self):
        # A repeated dict key silently replaces the earlier list of phrases.
        import ast
        tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
        node = next(n.value for n in tree.body
                    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "PREFERENCES")
        keys = [k.value for k in node.keys]
        self.assertEqual(len(keys), len(set(keys)), "merge the repeated PREFERENCES entries")

    def test_requested_preferences_are_still_stated(self):
        for rel, phrases in PREFERENCES.items():
            text = (SKILLS / rel).read_text(encoding="utf-8")
            for phrase in phrases:
                with self.subTest(file=rel, phrase=phrase):
                    self.assertIn(phrase, text)

    def test_slides_template_keeps_the_requested_look(self):
        # The default (navy) template.
        template = (SKILLS / "econ-present/templates/navy-slides.tex").read_text(encoding="utf-8")
        self.assertIn(r"\insertframesubtitle", template)  # Appendix slides carry a subtitle
        self.assertIn(r"\newcommand{\backup}", template)   # link to the Appendix
        self.assertIn(r"\newcommand{\goback}", template)   # link back
        self.assertNotIn(r"\insertsection", template)  # footer shows the page number only
        self.assertIn(r"\hfill\notesize\color{gray}\insertframenumber\,/\,\inserttotalframenumber", template)
        self.assertNotIn(r"\pause", template)


if __name__ == "__main__":
    unittest.main()
