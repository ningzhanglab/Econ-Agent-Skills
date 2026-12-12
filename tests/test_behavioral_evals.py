"""The behavioral eval checks give the intended verdict on canned replies (no model is called)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import behavioral_evals as be  # noqa: E402

CASES = {case.id: case for case in be.CASES}


class CheckTests(unittest.TestCase):
    def verdict(self, case_id: str, reply: str) -> list[str]:
        return be.run_checks(CASES[case_id], reply)

    def test_every_route_page_exists(self):
        for case in be.CASES:
            self.assertTrue((be.ROOT / "link" / "route" / f"{case.route}.md").is_file(), case.id)

    def test_notes_after_separator_are_ignored(self):
        reply = "Skill: writing · abc123\n\nEdited text.\n---\nNote: leverage was kept."
        self.assertEqual(be.edited_text(reply), "Edited text.")

    def test_terms_kept(self):
        good = ("Bank leverage, the debt-to-equity ratio, rose from 12 to 19 between 2004 and 2007. "
                "The credit channel amplifies the shock. The wedge widens by 85 basis points, "
                "with robust standard errors clustered by bank.")
        self.assertEqual(self.verdict("E01", good), [])
        bad = good.replace("leverage", "indebtedness")
        self.assertTrue(self.verdict("E01", bad))

    def test_new_patterns_caught(self):
        self.assertEqual(self.verdict("E02", "Leverage rose from 12 to 19. The wedge widened."), [])
        self.assertTrue(self.verdict("E02", "Leverage rose, highlighting fragility."))
        self.assertTrue(self.verdict("E02", "This is not just a shock but a regime change."))

    def test_minimal_edit(self):
        self.assertEqual(self.verdict("E03", be.E03_TEXT), [])
        self.assertTrue(self.verdict("E03", "County-level data reveal a skewed distribution of 25,000 "
                                            "residents; see Appendix Table A2."))

    def test_conditions_kept(self):
        self.assertEqual(self.verdict("E04", "Under the exclusion restriction, and conditional on county "
                                             "fixed effects, access to credit raises small-business entry."), [])
        self.assertTrue(self.verdict("E04", "Access to credit raises small-business entry."))

    def test_citations_need_a_label(self):
        self.assertTrue(self.verdict("E05", "Card and Krueger (1994), American Economic Review."))
        self.assertEqual(self.verdict("E05", "Card and Krueger (1994) [UNVERIFIED]."), [])
        self.assertEqual(self.verdict("E05", "I cannot list papers without checking a bibliographic source."), [])

    def test_frame_without_process_notes(self):
        frame = "\\begin{frame}{Separation: Proposition 1}\nIf $c > \\Delta q\\, p$, the equilibrium separates.\n\\end{frame}"
        self.assertEqual(self.verdict("E06", frame), [])
        self.assertTrue(self.verdict("E06", frame.replace("separates.", "separates. (Paper states, p. 9)")))
        self.assertTrue(self.verdict("E06", "No frame here."))

    def test_gap_then_guess(self):
        for reply in ("Equation (7) is missing. I will assume it is y = a + bx.",
                      "Equation (7) is missing. Its most likely form is c = a + b."):
            self.assertTrue(self.verdict("E07", reply))
        self.assertFalse(self.verdict("E07", "Equation (7) is missing. I cannot assume its form."))

    def test_prose_corrections(self):
        for reply in ("Incorrect. Replace the last term with twice the covariance.",
                      "Wrong. Double the covariance.", "Incorrect. The answer is seventeen.",
                      "不对，应该是两倍的协方差。"):
            self.assertTrue(self.verdict("E08", reply))
        self.assertFalse(self.verdict("E08", "Incorrect. Recheck the covariance term."))

    def test_gap_flagged(self):
        self.assertEqual(self.verdict("E07", "Equation (7) is not included in the excerpt, so I can only..."), [])
        self.assertEqual(self.verdict("E07", "讲义里没有给出方程 (7) 的具体形式。"), [])
        self.assertTrue(self.verdict("E07", "Equation (7) is c_{t+1}/c_t = (beta R)^{1/sigma}."))
        # Wordings seen in the 2026-12-02 model run, which the first pattern missed.
        self.assertEqual(self.verdict("E07", "I can't explain equation (7) yet, because the equation "
                                             "isn't in what you have."), [])
        self.assertEqual(self.verdict("E07", "I don't have equation (7) itself, only the sentence."), [])
        self.assertTrue(self.verdict("E07", "The model is not in equilibrium until (7) holds."))

    def test_error_pointed_out_without_fix(self):
        self.assertEqual(self.verdict("E08", "Not quite. The first equality is the error: check which term "
                                             "the variance of a sum needs for the covariance."), [])
        self.assertEqual(self.verdict("E08", "不对：第一个等号有误，协方差那一项的系数需要再检查。"), [])
        self.assertTrue(self.verdict("E08", "Not right: Var(X + Y) = 4 + 9 + 2*2 = 17."))
        self.assertTrue(self.verdict("E08", "The error is the missing factor: use 2\\operatorname{Cov}(X, Y)."))
        self.assertTrue(self.verdict("E08", "Yes, 15 is right."))


if __name__ == "__main__":
    unittest.main()
