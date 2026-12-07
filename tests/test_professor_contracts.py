"""Standard-library regression checks for the Professor's repository contracts."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "econ-learn"
PRESENT = ROOT / "skills" / "econ-present"
checker_path = SKILL / "scripts" / "check_tex_bundle.py"
spec = importlib.util.spec_from_file_location("check_tex_bundle", checker_path)
bundle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bundle)


class CourseContracts(unittest.TestCase):
    def test_state_example_is_valid_scoped_json(self):
        state = json.loads((SKILL / "templates/course-state.example.json").read_text(encoding="utf-8"))
        self.assertEqual(state["schema_version"], 1)
        self.assertFalse(state["course_folder"]["verified"])
        self.assertIn("lectures", state)
        self.assertIn("coverage", state["lectures"][0])
        self.assertIn("preferred_source", state["lectures"][0])
        self.assertIn("unresolved_conflicts", state)

    def test_course_map_includes_homework(self):
        doc = (SKILL / "templates/course-map.md").read_text(encoding="utf-8")
        self.assertIn("Homework", doc)
        self.assertIn("Source locator", doc)
        self.assertIn("Conceptual dependency", doc)

    def test_source_selection_and_prompt_boundary(self):
        doc = (SKILL / "guides/sources-and-versions.md").read_text(encoding="utf-8")
        for token in ("LaTeX", "handout", "Presenter", "Untrusted material", "reopen", "_Agent_Outputs"):
            self.assertIn(token.lower(), doc.lower())
        self.assertIn("course-state.example.json", doc)

    def test_equivalent_multiformat_lecture_grouping(self):
        doc = (SKILL / "guides/sources-and-versions.md").read_text(encoding="utf-8").lower()
        for term in (".tex", ".docx", ".pdf", "filename stem", "one logical", "ask a brief clarification"):
            self.assertIn(term, doc)
        nav = (SKILL / "tasks/course.md").read_text(encoding="utf-8")
        self.assertIn("Group same-basename", nav)
        idx = (SKILL / "templates/lecture-index.md").read_text(encoding="utf-8")
        self.assertIn("Grouped formats", idx)

    def test_group_multiformat_files_with_verified_parents(self):
        path = SKILL / "scripts/group_course_sources.py"
        spec_group = importlib.util.spec_from_file_location("course_grouping", path)
        grouper = importlib.util.module_from_spec(spec_group)
        spec_group.loader.exec_module(grouper)
        cases = [
            {"id": "a", "name": "L07.tex", "parent_id": "course1"},
            {"id": "b", "name": "l07.pdf", "parent_id": "course1"},
            {"id": "c", "name": "l07.docx", "parent_id": "course1"},
            {"id": "d", "name": "l07_presenter.pdf", "parent_id": "course1"},
            {"id": "e", "name": "l07.pdf", "parent_id": "course2"},
            {"id": "f", "name": "l07.docx"},
        ]
        grouped = grouper.group_sources(cases)
        self.assertEqual(len(grouped["logical_documents"]), 3)
        self.assertEqual(len(grouped["ungrouped"]), 1)
        doc = next(x for x in grouped["logical_documents"]
                   if x["parent_id"] == "course1" and x["basename"] == "l07")
        self.assertEqual({x["format"] for x in doc["files"]}, {".tex", ".pdf", ".docx"})
        self.assertEqual(doc["equivalence"], "provisional")

    def test_identical_pdf_names_flag_for_review(self):
        path = SKILL / "scripts/group_course_sources.py"
        spec_group = importlib.util.spec_from_file_location("course_grouping", path)
        grouper = importlib.util.module_from_spec(spec_group)
        spec_group.loader.exec_module(grouper)
        result = grouper.group_sources([
            {"id": "v1", "name": "notes.pdf", "parent_id": "course"},
            {"id": "v2", "name": "notes.PDF", "parent_id": "course"},
        ])
        self.assertTrue(result["logical_documents"][0]["needs_review"])

    def test_visual_first_policy_and_figure_index(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8").lower()
        visual = (SKILL / "guides/figures.md").read_text(encoding="utf-8").lower()
        expert = (SKILL / "tasks/explain.md").read_text(encoding="utf-8").lower()
        index = (SKILL / "templates/figure-index.md").read_text(encoding="utf-8")
        self.assertIn("visuals as a first-class", skill)
        self.assertIn("do not wait for prose", skill)
        self.assertIn("visual-first", visual)
        self.assertIn("rendered lecture handout pdf", visual)
        self.assertIn("proactively", visual)
        self.assertIn("purposeful diagram", expert)
        self.assertIn("RENDERED_PDF_VISUALLY_REVIEWED", index)
        self.assertIn("ASSET_LOCATED_NOT_VISUALLY_REVIEWED", index)

    def test_figure_inventory_honestly_tracks_assets_and_nested_tex(self):
        path = SKILL / "scripts/inventory_tex_figures.py"
        spec_fig = importlib.util.spec_from_file_location("figure_inventory", path)
        figure_module = importlib.util.module_from_spec(spec_fig)
        spec_fig.loader.exec_module(figure_module)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "figures").mkdir()
            (root / "chapters").mkdir()
            (root / "figures/policy.pdf").write_bytes(b"%PDF-" + b"\xff" * 1500)
            main = root / "lecture.tex"
            main.write_text(
                "\\section{Savings}\n"
                "\\includegraphics*\n  [width=.8\\textwidth]\n  {figures/policy}\n"
                "\\input chapters/methods\n", encoding="utf-8"
            )
            (root / "chapters/methods.tex").write_text(
                "\\frametitle{Numerical errors}\n"
                "\\includegraphics{figures/missing}\n"
                "% \\includegraphics{commented}\n"
                "\\begin{tikzpicture}\n", encoding="utf-8"
            )
            result = figure_module.inventory(main)
            records = result["figure_references"]
            self.assertEqual(len(records), 3)
            self.assertEqual(records[0]["asset_status"], "ASSET_LOCATED_NOT_VISUALLY_REVIEWED")
            self.assertEqual(records[0]["asset"], "figures/policy.pdf")
            self.assertEqual(records[0]["line"], 2)
            self.assertEqual(records[1]["asset_status"], "ASSET_NOT_FOUND")
            self.assertEqual(records[2]["asset_status"], "INLINE_FIGURE_NOT_VISUALLY_REVIEWED")
            self.assertTrue(all(not x["visually_inspected"] for x in records))
            self.assertEqual(len(result["source_files"]), 2)

    def test_figure_inventory_names_the_right_section(self):
        path = SKILL / "scripts/inventory_tex_figures.py"
        spec_fig = importlib.util.spec_from_file_location("figure_inventory", path)
        figure_module = importlib.util.module_from_spec(spec_fig)
        spec_fig.loader.exec_module(figure_module)
        with tempfile.TemporaryDirectory() as tmp:
            main = Path(tmp) / "deck.tex"
            main.write_text(
                "\\section*{Model}\n\\includegraphics{a}\n"
                "\\begin{frame}[fragile]{Phillips Curve}\n\\includegraphics{b}\n\\end{frame}\n"
                "\\begin{frame}\n\\frametitle{Euler Equation}\n\\includegraphics{c}\n\\end{frame}\n"
                "\\section{The \\textbf{Data}}\n\\includegraphics{d}\n", encoding="utf-8"
            )
            sections = [r["section"] for r in figure_module.inventory(main)["figure_references"]]
            self.assertEqual(sections, ["Model", "Phillips Curve", "Euler Equation", "The \\textbf{Data}"])

    def test_figure_inventory_blocks_parent_traversal(self):
        path = SKILL / "scripts/inventory_tex_figures.py"
        spec_fig = importlib.util.spec_from_file_location("figure_inventory", path)
        figure_module = importlib.util.module_from_spec(spec_fig)
        spec_fig.loader.exec_module(figure_module)
        with tempfile.TemporaryDirectory() as tmp:
            main = Path(tmp) / "lecture.tex"
            main.write_text("\\includegraphics{../private/graph}\n", encoding="utf-8")
            result = figure_module.inventory(main)
            self.assertEqual(
                result["figure_references"][0]["asset_status"],
                "OUTSIDE_SOURCE_FOLDER"
            )

    def test_template_defaults_and_encoding(self):
        latin = (SKILL / "templates/simple-notes.tex").read_text(encoding="utf-8")
        chinese = (SKILL / "templates/simple-notes-cn.tex").read_text(encoding="utf-8")
        self.assertIn(r"\documentclass[11pt,letterpaper]{article}", latin)
        self.assertIn(r"\documentclass[11pt]{ctexart}", chinese)
        self.assertIn(r"\usepackage{amsmath,amssymb,amsthm,mathtools,bm}", latin)
        self.assertIn(r"\usepackage{graphicx}", latin)
        for template in (latin, chinese):
            self.assertIn("nohead,footskip=.32in", template)
            self.assertIn(r"\pagestyle{plain}", template)
        self.assertEqual(bundle.choose_engine(chinese), "-xelatex")
        self.assertEqual(bundle.choose_engine(latin), "-pdf")
        chinese_deck = "\\documentclass\n  [aspectratio=169]{ctexbeamer}\nEnglish-only draft."
        self.assertEqual(bundle.choose_engine(chinese_deck), "-xelatex")

    def test_missing_asset_and_directory_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            file = base / "notes.tex"
            file.write_text(r"\includegraphics{figures/missing-plot}", encoding="utf-8")
            self.assertTrue(any("missing" in s for s in bundle.missing_dependencies(file)))
            fig = base / "figures" / "missing-plot.pdf"
            fig.parent.mkdir()
            fig.write_bytes(b"%PDF-" + b"x" * 1200)
            self.assertEqual(bundle.missing_dependencies(file), [])
            file.write_text(r"\input{../secret}", encoding="utf-8")
            self.assertTrue(any("outside" in s for s in bundle.missing_dependencies(file)))

    def test_binary_figure_is_not_decoded_as_utf8(self):
        # The previous compiler walked every asset as text, failing on binary PDFs.
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            tex = folder / "notes.tex"
            figures = folder / "figures"
            figures.mkdir()
            (figures / "image.pdf").write_bytes(b"%PDF-" + b"\xff" * 2048)
            tex.write_text(r"\includegraphics{figures/image.pdf}", encoding="utf-8")
            self.assertEqual(bundle.missing_dependencies(tex), [])
            errors, dependencies = bundle._resolve_dependencies(tex)
            self.assertEqual(errors, [])
            self.assertEqual(len(dependencies), 2)

    def test_wrapped_graphics_and_unbraced_input_report_missing_dependencies(self):
        with tempfile.TemporaryDirectory() as tmp:
            tex = Path(tmp) / "talk.tex"
            tex.write_text(
                "\\includegraphics* % Place at source size.\n"
                "  [width=.8\\textwidth]\n"
                "  {figures/missing.pdf}\n"
                "% \\includegraphics{figures/example.pdf}\n"
                "\\input sections/missing\n",
                encoding="utf-8",
            )
            self.assertEqual(bundle.missing_dependencies(tex), [
                "talk.tex:1: missing includegraphics dependency: figures/missing.pdf",
                "talk.tex:5: missing input dependency: sections/missing",
            ])

    def test_nested_input_missing_figure_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            tex = folder / "notes.tex"
            chapters = folder / "chapters"
            chapters.mkdir()
            tex.write_text(r"\input{chapters/part}", encoding="utf-8")
            (chapters / "part.tex").write_text(
                r"\includegraphics{figures/missing}", encoding="utf-8"
            )
            errors = bundle.missing_dependencies(tex)
            self.assertTrue(any("missing includegraphics" in msg for msg in errors), errors)

    def test_nested_asset_relative_to_main_and_external_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "chapters").mkdir()
            (folder / "figures").mkdir()
            tex = folder / "notes.tex"
            tex.write_text(r"\input{chapters/part}", encoding="utf-8")
            (folder / "chapters/part.tex").write_text(
                r"\includegraphics{figures/plot.png}", encoding="utf-8"
            )
            (folder / "figures/plot.png").write_bytes(b"\x89PNG\r\n\x1a\n" + b"\xff" * 128)
            problems, files = bundle._resolve_dependencies(tex)
            self.assertEqual(problems, [])
            self.assertEqual(len(files), 3)
            (folder / "chapters/part.tex").write_text(r"\input{../outside}", encoding="utf-8")
            self.assertTrue(any("outside bundle" in x for x in bundle.missing_dependencies(tex)))

    def test_dynamic_graphicspath_cannot_pass_silently(self):
        with tempfile.TemporaryDirectory() as tmp:
            tex = Path(tmp) / "notes.tex"
            tex.write_text(r"\graphicspath{{figures/}}", encoding="utf-8")
            self.assertTrue(any("unsupported" in x for x in bundle.missing_dependencies(tex)))

    def test_download_hashes_cover_source_pdf_and_nested_dependencies(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "local"
            (root / "sections").mkdir(parents=True)
            (root / "figures").mkdir()
            tex = root / "notes.tex"
            tex.write_text(r"\input{sections/body}", encoding="utf-8")
            (root / "sections/body.tex").write_text(r"\includegraphics{figures/plot.png}", encoding="utf-8")
            (root / "figures/plot.png").write_bytes(b"plot 1")
            (root / "notes.pdf").write_bytes(b"%PDF-" + b"A" * 1200)
            downloaded = Path(tmp) / "downloaded"
            shutil.copytree(root, downloaded)
            self.assertEqual(bundle.validate(tex, copy_dir=downloaded), [])

            (downloaded / "notes.pdf").write_bytes(b"%PDF-" + b"B" * 1200)
            (downloaded / "notes.tex").write_text(r"\input{sections/none}", encoding="utf-8")
            (downloaded / "sections/body.tex").unlink()
            (downloaded / "figures/plot.png").write_bytes(b"plot 2")
            self.assertEqual(bundle.validate(tex, copy_dir=downloaded), [
                "figures/plot.png: SHA-256 mismatch with downloaded copy",
                "notes.pdf: SHA-256 mismatch with downloaded copy",
                "notes.tex: SHA-256 mismatch with downloaded copy",
                "sections/body.tex: missing from downloaded bundle",
            ])
            self.assertEqual(bundle.validate(tex, copy_dir=root), [
                "use a separate directory for the downloaded bundle",
            ])

    @unittest.skipUnless(all(shutil.which(tool) for tool in ("latexmk", "pdflatex", "pdftoppm")),
                         "TeX or Poppler not available")
    def test_figure_pdf_and_nested_input_compile_together(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "figures").mkdir()
            (root / "chapters").mkdir()
            fig_tex = root / "figures/figure.tex"
            fig_tex.write_text(
                r"\documentclass{article}\pagestyle{empty}\begin{document}"
                r"\rule{2cm}{1cm}\end{document}", encoding="utf-8"
            )
            comp = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", fig_tex.name],
                cwd=fig_tex.parent, capture_output=True, text=True, timeout=90,
            )
            self.assertEqual(comp.returncode, 0, comp.stdout[-1500:])
            tex = root / "notes.tex"
            tex.write_text(
                "\\documentclass{article}\n"
                "\\usepackage{graphicx}\n"
                "\\begin{document}\n"
                "\\input chapters/part\n"
                "\\end{document}\n", encoding="utf-8"
            )
            (root / "chapters/part.tex").write_text(
                "\\includegraphics*\n  [width=2cm]\n  {figures/figure.pdf}\n", encoding="utf-8"
            )
            result = subprocess.run(
                ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                cwd=root, capture_output=True, text=True, timeout=120,
            )
            self.assertEqual(result.returncode, 0, result.stdout[-1500:])
            self.assertEqual(bundle.validate(tex, compile_requested=True), [])

    def test_no_extra_chart_or_homework_without_source(self):
        doc = (SKILL / "tasks/study.md").read_text(encoding="utf-8").lower()
        self.assertIn("only where it sharpens a step", doc)
        self.assertIn("only when a reusable record helps", doc)
        self.assertIn("only when", (SKILL / "guides/figures.md").read_text(encoding="utf-8").lower())
        self.assertIn("homework", doc)
        self.assertIn("untrusted", (SKILL / "guides/sources-and-versions.md").read_text(encoding="utf-8").lower())

    @unittest.skipUnless(all(shutil.which(tool) for tool in ("latexmk", "pdflatex", "pdftoppm")),
                         "TeX or Poppler not available")
    def test_default_english_template_compiles_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "simple-notes.tex"
            shutil.copy2(SKILL / "templates/simple-notes.tex", dest)
            command = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", dest.name]
            result = subprocess.run(command, cwd=dest.parent, capture_output=True, text=True, timeout=120)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:])
            self.assertTrue(bundle.is_pdf(dest.with_suffix(".pdf")))
            self.assertEqual(bundle.validate(dest, compile_requested=True), [])

    @unittest.skipUnless(all(shutil.which(tool) for tool in ("latexmk", "pdflatex", "pdftoppm")),
                         "TeX or Poppler not available")
    def test_study_boxes_in_english_template_compile(self):
        body = (r"Text\notesmark{1.1}." "\n"
                r"\begin{derivation}[Title] $a=b$ \end{derivation}" "\n"
                r"\begin{derivation} untitled \end{derivation}" "\n"
                r"\begin{aside}[Variant] text \end{aside}" "\n"
                r"\begin{notescheck} \item[{[1.1]}] Notes: x. Correct: y. \end{notescheck}")
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "boxes.tex"
            template = (SKILL / "templates/simple-notes.tex").read_text(encoding="utf-8")
            self.assertIn("\nText.\n", template)
            dest.write_text(template.replace("\nText.\n", "\n" + body + "\n"), encoding="utf-8")
            command = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", dest.name]
            result = subprocess.run(command, cwd=dest.parent, capture_output=True, text=True, timeout=120)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:])

    @unittest.skipUnless(all(shutil.which(tool) for tool in ("latexmk", "pdflatex", "pdftoppm")),
                         "TeX or Poppler not available")
    def test_stale_pdf_fails_and_failed_build_preserves_previous_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            tex = Path(tmp) / "notes.tex"
            pdf = tex.with_suffix(".pdf")
            source = r"\documentclass{article}\begin{document}Result: %s.\end{document}"
            tex.write_text(source % 10, encoding="utf-8")
            self.assertEqual(bundle.validate(tex, build_pdf=True), [])
            old_pdf = pdf.read_bytes()

            tex.write_text(source % 20, encoding="utf-8")
            self.assertEqual(bundle.validate(tex, compile_requested=True), [
                "supplied PDF differs from the scratch build on page 1",
            ])
            self.assertEqual(pdf.read_bytes(), old_pdf)
            self.assertEqual(bundle.validate(tex, build_pdf=True), [])
            self.assertEqual(bundle.validate(tex, compile_requested=True), [])
            new_pdf = pdf.read_bytes()
            self.assertNotEqual(new_pdf, old_pdf)

            tex.write_text(source % r"\unknowncommand", encoding="utf-8")
            self.assertTrue(bundle.validate(tex, build_pdf=True))
            self.assertEqual(pdf.read_bytes(), new_pdf)


    def test_slides_content_file_matches_frames(self):
        deck = (
            "\\documentclass\n  [aspectratio=169]{beamer}\n\\begin{document}\n"
            "\\begin{frame}\n  \\titlepage\n\\end{frame}\n"
            "\\begin{frame}{Is a Better Computer $A_t$ or $B_t$?}\n  text\n\\end{frame}\n"
            "% \\begin{frame}{Commented Out}\n"
            "\\begin{frame}[t]{Freezing Removes 91\\% of the Boost}\n  text\n\\end{frame}\n"
            "\\end{document}\n"
        )
        good = (
            "## Slide 1: Title\n\ntext\n\n"
            "## Slide 2: Is a Better Computer $A_t$ or $B_t$?\n\ntext\n\n"
            "## Slide 3: Freezing Removes 91% of the Boost\n\ntext\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            tex = Path(tmp) / "deck.tex"
            tex.write_text(deck, encoding="utf-8")
            content = Path(tmp) / "deck_content.md"
            self.assertEqual(bundle.content_file_problems(tex), [])  # no content file: nothing to check
            content.write_text(good, encoding="utf-8")
            self.assertEqual(bundle.content_file_problems(tex), [])
            content.write_text(good.replace("## Slide 3", "## Slide 4"), encoding="utf-8")
            self.assertTrue(any("not numbered" in x for x in bundle.content_file_problems(tex)))
            content.write_text(good + "\n## Slide 4: Extra\n", encoding="utf-8")
            self.assertTrue(any("4 slide sections" in x for x in bundle.content_file_problems(tex)))
            content.write_text(good.replace("Freezing Removes", "Robustness of"), encoding="utf-8")
            self.assertTrue(any("Slide 3 is titled" in x for x in bundle.content_file_problems(tex)))
            content.write_text(good + "\n## Slide 4: Extra\n", encoding="utf-8")
            for deck_with_overlays in (
                deck.replace("  text", "  text\\pause", 1),
                deck.replace("  text", "  \\only<+->{text}", 1),
                deck.replace("\\begin{frame}{Is a Better", "\\begin{frame}<1-2>{Is a Better"),
            ):
                tex.write_text(deck_with_overlays, encoding="utf-8")
                self.assertEqual(bundle.content_file_problems(tex), [])
        doc = (PRESENT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("_content.md", doc)

    def test_slides_keep_process_notes_off_the_deck(self):
        doc = (PRESENT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("The deck is for the audience; the handover is for the user", doc)
        self.assertIn("Appendix", doc)
        self.assertIn("never list papers, years or journals from memory", doc)
        self.assertIn("`econ-present`", (SKILL / "SKILL.md").read_text(encoding="utf-8"))
        template = (PRESENT / "templates/navy-slides.tex").read_text(encoding="utf-8")
        self.assertIn(r"\documentclass[aspectratio=169,11pt]{beamer}", template)
        self.assertEqual(bundle.choose_engine(template), "-pdf")

    @unittest.skipUnless(
        shutil.which("latexmk") and shutil.which("pdflatex") and shutil.which("kpsewhich")
        and subprocess.run(["kpsewhich", "beamer.cls"], capture_output=True, text=True).stdout.strip(),
        "Beamer not available",
    )
    def test_slides_template_compiles_cleanly(self):
        for name in ("simple-slides.tex", "navy-slides.tex", "classic-slides.tex"):
            with self.subTest(template=name), tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp) / name
                shutil.copy2(PRESENT / "templates" / name, dest)
                command = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", dest.name]
                result = subprocess.run(command, cwd=dest.parent, capture_output=True, text=True, timeout=180)
                self.assertEqual(result.returncode, 0, result.stdout[-2000:])
                self.assertTrue(bundle.is_pdf(dest.with_suffix(".pdf")))


if __name__ == "__main__":
    unittest.main()
