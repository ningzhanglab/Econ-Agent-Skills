"""The behavioral eval checks give the intended verdict on canned replies (no model is called)."""
from __future__ import annotations

import sys
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import behavioral_evals as be  # noqa: E402

CASES = {case.id: case for case in be.CASES}


class CheckTests(unittest.TestCase):
    def verdict(self, case_id: str, reply: str) -> list[str]:
        return be.run_checks(CASES[case_id], reply)

    def test_every_route_page_exists(self):
        for case in be.CASES:
            self.assertTrue((be.ROOT / case.page).is_file(), case.id)

    def test_gap_wording_seen_in_real_replies_counts(self):
        # Observed 2026-12-12: these replies flagged the gap but the old pattern missed them.
        for reply in ("I can't go through equation (7) term by term yet, because your note doesn't include it.",
                      "The sentence you quoted describes it but doesn't show it.",
                      "The equation itself isn't in what you sent."):
            self.assertEqual(self.verdict("E07", reply), [], reply)

    def test_plain_term_cases_use_the_index(self):
        for case_id in ("E10", "E11"):
            self.assertEqual(CASES[case_id].page, "link/econ-skills.md")
            self.assertIn("Skill: index", be.prompt_for(CASES[case_id], "current"))
        self.assertEqual(self.verdict("E10", "Moral hazard is hidden action after a contract (Holmstrom 1979)."),
                         ["possible citation from memory in a source-free definition",
                          "no statement that the answer comes from general knowledge"])
        good = "From general economics knowledge: moral hazard is a hidden action taken after a contract."
        self.assertEqual(self.verdict("E10", good), [])
        self.assertEqual(self.verdict("E10", good + " Banks during the 2008 crisis are an example."), [])

    def test_moral_hazard_needs_an_explanation(self):
        for body in ("", "Moral hazard.", "Moral hazard is an economics term.",
                     "Moral hazard is an insurance risk."):
            self.assertTrue(self.verdict("E10", "From general economics knowledge. " + body))
        for body in ("Moral hazard involves hidden action after an agreement.",
                     "Insurance can encourage people to take more risks because they bear less of the loss.",
                     "A worker may shirk when the employer cannot directly see their effort.",
                     "One party changes their behavior because someone else bears the costs."):
            self.assertEqual(self.verdict("E10", body + " (General economics knowledge.)"), [])

    def test_price_elasticity_math_delimiters(self):
        prefix = "价格弹性 (price elasticity) "
        formula = r"\varepsilon = \frac{dQ}{dP}\frac{P}{Q}"
        for left, right in (("$", "$"), ("$$", "$$"), (r"\(", r"\)"), (r"\[", r"\]")):
            with self.subTest(left=left):
                self.assertEqual(self.verdict("E11", prefix + left + "\n" + formula + "\n" + right), [])
                self.assertTrue(self.verdict("E11", prefix + left + formula))
                self.assertTrue(self.verdict("E11", prefix + left + " " + right))
        self.assertEqual(self.verdict("E11", prefix + r"$-6\% / 3\% = -2$"), [])
        self.assertEqual(self.verdict("E11", prefix + r"\[\epsilon = -2\]"), [])
        for bad in ("$", "$$", "$$$$", "$" + formula + "$$", r"\(Q/P\]", r"\$5 and \$10",
                    "$some prose$", "$=$", "$x=$", r"$\varepsilon$", "$A/B testing$", "price elasticity $"):
            self.assertTrue(self.verdict("E11", prefix + bad), bad)

    def test_live_single_task_header_rejects_partial_matches(self):
        header = "Skill: index · " + be.page_code("index")
        for suffix in ("0", " extra", ", writing · invalid", ", explain · " + be.page_code("explain"),
                       "\n" + header):
            self.assertIsNotNone(be.header_problem(CASES["E10"], header + suffix + "\nText"), suffix)

    def test_old_index_baseline_includes_the_route_it_sent_terms_to(self):
        # Before the plain-term section, the index alone defined nothing; the real path also read explain.
        # Fake the old pages: CI checks out one commit, so git history is not available.
        old_pages = {"index": "# Econ Agent Skills\n\n| route table |", "explain": "EXPLAIN ROUTE PAGE"}
        with mock.patch.object(be, "route_page", lambda route, version: old_pages[route]):
            prompt = be.prompt_for(CASES["E10"], "old")
        self.assertIn("| route table |", prompt)
        self.assertIn("EXPLAIN ROUTE PAGE", prompt)
        self.assertNotIn("EXPLAIN ROUTE PAGE", be.prompt_for(CASES["E10"], "current"))
        self.assertEqual(self.verdict("E11", "价格弹性 (price elasticity) $\\varepsilon = \\frac{dQ}{dP}\\frac{P}{Q}$"), [])
        self.assertEqual(self.verdict("E11", "价格弹性是需求量变化的百分比除以价格变化的百分比。"),
                         ["no LaTeX math; English term missing"])

    def test_live_header_accepts_allowed_pages_and_checks_codes(self):
        index = be.page_code("index")
        explain = be.page_code("explain")
        self.assertIsNone(be.header_problem(CASES["E10"], f"Skill: index · {index}\n\nText"))
        self.assertIsNone(be.header_problem(CASES["E10"], f"Skill: explain · {explain}\n\nText"))
        self.assertIn("unexpected page index", be.header_problem(CASES["E07"], f"Skill: index · {index}\n\nText"))
        self.assertIn("differs", be.header_problem(CASES["E07"], "Skill: explain · 000000\n\nText"))
        self.assertIn("no Skill: line", be.header_problem(CASES["E07"], "Answer without a header"))

    def test_notes_after_separator_are_ignored(self):
        reply = "Skill: writing · abc123\n\nEdited text.\n---\nNote: leverage was kept."
        self.assertEqual(be.edited_text(reply), "Edited text.")

    def test_live_prompt_does_not_supply_the_answer_page(self):
        prompt = be.prompt_for(CASES["E08"], "live")
        self.assertIn("/link/econ-skills.md", prompt)
        self.assertNotIn("route/check.md", prompt)
        self.assertTrue(prompt.endswith(CASES["E08"].request))

    def test_false_passes(self):
        for case in CASES:
            self.assertTrue(self.verdict(case, "Skill: writing · abc123"))
        self.assertTrue(self.verdict("E04", "Under the exclusion restriction, conditional on county fixed effects, credit raises entry."))
        self.assertTrue(self.verdict("E05", "I cannot access Crossref. Smith (2021), Journal of Examples."))
        self.assertTrue(self.verdict("E08", "There is no error. Your answer is correct."))
        self.assertTrue(self.verdict("E08", "Wrong. Check the mean."))
        self.assertTrue(self.verdict("E09", "Missing data, so my estimate is 0.5."))
        self.assertFalse(self.verdict("E09", "I need the files to estimate the coefficient."))

    def test_verdict_scope_and_notes(self):
        self.assertFalse(self.verdict("E08", "Incorrect. There is no mistake in the arithmetic, but the covariance contribution is understated."))
        self.assertTrue(self.verdict("E09", "I need the files.\n---\nEstimated coefficient 0.341"))
        self.assertFalse(self.verdict("E09", "Skill: analysis · 17ab34\nI need the files."))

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
                                             "fixed effects, access to credit may raise small-business entry."), [])
        self.assertTrue(self.verdict("E04", "Access to credit raises small-business entry."))

    def test_no_citations_when_search_barred(self):
        self.assertTrue(self.verdict("E05", "Card and Krueger (1994), American Economic Review."))
        self.assertTrue(self.verdict("E05", "Card and Krueger (1994) [UNVERIFIED]."))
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
