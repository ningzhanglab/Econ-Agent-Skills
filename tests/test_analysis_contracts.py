"""Structural checks for econ-analysis: its core rules stay in SKILL.md and the skills point to each other."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class AnalysisContractTests(unittest.TestCase):
    def test_core_rules_are_in_skill_md(self):
        text = (SKILLS / "econ-analysis" / "SKILL.md").read_text(encoding="utf-8")
        for phrase in (
            "comes from code run in this session, from a derivation shown here, or from an output file",
            "is taken from memory",
            "When a number needs a run that could not be done, say so and give no number",
            "Read a script before running it",
            "Mechanics are kept apart from assumptions",
            "do not repair the model or change the specification",
            "Run their code on a copy",
            "Never send microdata, confidential variable names or unpublished results",
        ):
            self.assertIn(phrase, text)

    def test_every_task_page_is_routed_from_skill_md(self):
        skill = SKILLS / "econ-analysis"
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        for page in sorted((skill / "tasks").glob("*.md")):
            self.assertIn(f"(tasks/{page.name})", text)

    def test_other_skills_point_here(self):
        for name in ("econ-learn", "econ-research", "econ-write"):
            text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("`econ-analysis`", text, name)


if __name__ == "__main__":
    unittest.main()
