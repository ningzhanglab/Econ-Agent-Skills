"""Offline checks for the link editions used by the paste-a-link method."""
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_link_editions", ROOT / "tools" / "build_link_editions.py")
le = importlib.util.module_from_spec(spec)
spec.loader.exec_module(le)

URL_RE = re.compile(re.escape(le.RAW_BASE) + r"/(?:skills|link)/[^\s)`]+")
ANY_LINK_RE = re.compile(r"\]\(([^)\s]+)")


class LinkEditionTests(unittest.TestCase):
    def test_committed_link_editions_match_the_skills(self):
        generated = le.generated_pages()
        self.assertEqual(set((ROOT / "link").rglob("*.md")), set(generated))
        for target, text in generated.items():
            with self.subTest(page=target.relative_to(ROOT)):
                self.assertEqual(target.read_text(encoding="utf-8"), text)

    def test_no_relative_link_is_left(self):
        for target, text in le.generated_pages().items():
            for link in ANY_LINK_RE.findall(text):
                self.assertTrue(link.startswith(("https://", "http://", "#")), f"{target}: {link}")

    def test_every_skill_address_points_to_a_real_file(self):
        for target, text in le.generated_pages().items():
            for url in URL_RE.findall(text):
                path = ROOT / url.removeprefix(le.RAW_BASE + "/")
                self.assertTrue(path.is_file(), f"{target}: {url}")

    def test_homework_links_to_its_guide_and_example_directly(self):
        page = ROOT / "link" / "econ-learn" / "tasks" / "solve.md"
        text = page.read_text(encoding="utf-8")
        self.assertIn(f"{le.RAW_BASE}/link/econ-learn/guides/time-series.md", text)
        self.assertIn(f"{le.RAW_BASE}/link/econ-learn/examples/omitted-variable-homework-example.md", text)

    def test_link_reading_note_is_present(self):
        for name in le.bz.skill_names():
            text = le.render(ROOT / "skills" / name)
            self.assertIn("reading this skill from a link", text)

    def test_index_page_is_current_and_names_every_skill(self):
        names = le.bz.skill_names()
        target = ROOT / "link" / f"{le.INDEX_NAME}.md"
        self.assertTrue(target.is_file(), f"missing {target}")
        text = target.read_text(encoding="utf-8")
        self.assertEqual(text, le.render_index())
        for name in names:
            self.assertIn(f"{le.RAW_BASE}/link/{name}.md", text)
            self.assertTrue((ROOT / "link" / f"{name}.md").is_file(), name)
            # Keep edition codes out of the index.
            self.assertNotIn(le.edition_code(ROOT / "skills" / name), text, name)

    def test_every_route_page_holds_its_files_and_fits_one_fetch(self):
        for name, _, skill_name, files in le.ROUTES:
            with self.subTest(route=name):
                skill = ROOT / "skills" / skill_name
                page = (ROOT / "link" / "route" / f"{name}.md").read_text(encoding="utf-8")
                included = {(skill / rel).resolve(): le.anchor_for(rel) for rel in ("SKILL.md", *files)}
                self.assertLessEqual(len(page.encode("utf-8")), le.ROUTE_BUDGET)
                self.assertIn(f"`Skill: {name} · {le.edition_code(skill, name)}`", page)
                self.assertIn("choose the next route from the index", page)
                body = re.sub(r'^<a id="included-[^"]+"></a>\n', '', page, flags=re.M)
                self.assertIn(le.absolute_links(le.skill_body(skill), skill / "SKILL.md", skill, included), body)
                for rel in files:
                    text = (skill / rel).read_text(encoding="utf-8")
                    if rel.endswith(".md"):
                        self.assertIn(le.absolute_links(text, skill / rel, skill, included), body)
                        # A file on this page is never sent to another fetch.
                        self.assertNotIn(le.link_url(le.link_path(skill_name, Path(rel))), page)
                    else:
                        self.assertIn(text.rstrip(), page)

    def test_routes_keep_local_defaults_and_delivery_on_the_page(self):
        lecture = (ROOT / "link/route/study.md").read_text(encoding="utf-8")
        course = (ROOT / "link/route/course.md").read_text(encoding="utf-8")
        homework = (ROOT / "link/route/solve.md").read_text(encoding="utf-8")
        self.assertIn('[requested documents default](#included-tasks-deliver-file-md-defaults)', lecture)
        self.assertIn('[Deliver a file](#included-tasks-deliver-file-md)', course)
        self.assertLess(len(homework.encode("utf-8")), 48_000)
        self.assertNotIn('## Included: templates/simple-notes.tex', homework)

    def test_every_task_page_and_guide_is_on_some_route(self):
        for name in le.bz.skill_names():
            skill = ROOT / "skills" / name
            routed = {rel for _, _, s, files in le.ROUTES if s == name for rel in files}
            linked = set(le.LINKED_ONLY.get(name, ()))
            for folder in ("tasks", "guides"):
                for path in sorted((skill / folder).glob("*.md")):
                    rel = path.relative_to(skill).as_posix()
                    self.assertIn(rel, routed | linked, f"{name}: add it to a route or LINKED_ONLY")
            for rel in linked:
                self.assertNotIn(rel, routed, f"{name}: {rel} is both bundled and linked-only")
                self.assertTrue((ROOT / "link" / name / rel).is_file(), f"{name}: {rel} has no link page")

    def test_follow_the_readme_through_all_routes(self):
        prompt = next(line.strip() for line in (ROOT / "README.md").read_text().splitlines()
                      if line.strip().startswith("Use the Econ Agent Skills: https://"))
        self.assertIn("If the index fails", prompt)
        url, = URL_RE.findall(prompt)
        index = (ROOT / url.removeprefix(le.RAW_BASE + "/").rstrip(".")).read_text()
        self.assertIn("`explain`, `research`, then `writing`", index)
        codes = set()
        for url in URL_RE.findall(index):
            page = (ROOT / url.removeprefix(le.RAW_BASE + "/")).read_text()
            code = re.search(r"`([a-f0-9]{6})`", page.splitlines()[2])[1]
            self.assertNotIn(code, codes)
            codes.add(code)
            self.assertIn(f"Skill: {Path(url).stem} · {code}", page)
            self.assertNotIn("is not installed", page)
            if "/route/" in url:
                ids = re.findall(r'<a id="([^"]+)"', page)
                for target in re.findall(r"\]\(#([^)]+)\)", page):
                    self.assertEqual(ids.count(target), 1, (url, target))
        self.assertEqual(len(codes), len(le.ROUTES) + len(le.bz.skill_names()))

    def test_learning_routes_keep_their_own_mode_and_safeguards(self):
        for name, _, skill, _ in le.ROUTES:
            if skill != "econ-learn":
                continue
            text = (ROOT / f"link/route/{name}.md").read_text()
            self.assertEqual(re.findall(r"^\| `(\w+)` \|", text, re.M), [name])
            self.assertIn("Save a Learning Log only on explicit request", text)
            self.assertIn("Run their code on a copy", text)
            self.assertIn("Read a script before running it", text)


    def test_homework_route_links_each_field_guide(self):
        homework = (ROOT / "link/route/solve.md").read_text(encoding="utf-8")
        fields = ("macroeconomics", "microeconomics", "econometrics", "time-series", "finance", "math-camp")
        for rel in (f"guides/{field}.md" for field in fields):
            self.assertNotIn(f"## Included: {rel}", homework)
            self.assertIn(f"{le.RAW_BASE}/link/econ-learn/{rel}", homework)

    def test_index_and_readme_router_list_every_route(self):
        index = le.render_index()
        router = le.render_router()
        # About 1,050 bytes of rows for nine routes plus one more for econ-analysis (2026-11-29).
        # Raised from 1,800 for the web files sentence the user asked for (2026-12-02).
        self.assertLess(len(router.encode("utf-8")), 1900, "the router is pasted into Project instructions; keep it short")
        # Later messages in a chat must pick their page again (observed: agents skipped the skill mid-chat).
        self.assertIn("For every message, later ones included", router)
        for name, *_ in le.ROUTES:
            self.assertIn(le.route_url(name), index)
            self.assertIn(le.route_url(name), router)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(readme, le.readme_with_router(readme), "run python3 tools/build_link_editions.py")
        self.assertIn(router, readme)

    def test_readme_one_link_prompt_keeps_the_every_message_rule(self):
        # The main setup is one link to the index; the rule against skipping skills on
        # later messages must be in the pasted prompt and on the index page itself.
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        index_url = le.link_url(Path(f"{le.INDEX_NAME}.md"))
        self.assertIn(f"Use the Econ Agent Skills: {index_url}. For every message, later ones included", readme)
        self.assertIn("Pick the page again for every message", le.render_index())
        # At the user's request (2026-12-02): web chats save to the cloud source folder's `Agent Outputs`, uploads need no folder; stated in the prompts, not the skills.
        self.assertIn("Cloud sources: reuse the course or project output folder or create `Agent Outputs` there. Uploads: deliver in chat.", readme)
        self.assertIn("Cloud sources: reuse the course or project output folder or create `Agent Outputs` there. Uploads: deliver in chat.", le.render_router())

    # v3 (2026-12-12): a plain, source-free term is answered from the index alone.
    def test_index_plain_term_section_copies_its_source_lines(self):
        index = le.render_index()
        lines = le.index_lines()
        # SKILL.md: economic meaning, math, answer first; explain.md: length, no source, a term;
        # shared: language. Answer first was added after blind grading (2026-12-12).
        self.assertEqual(len(lines), 7)
        for line in lines:
            self.assertIn(line + "\n", index)
            self.assertNotIn("link-index", line)
        marked = [rel for rel in le.INDEX_SOURCES if le.INDEX_MARK.strip() in (ROOT / rel).read_text(encoding="utf-8")]
        self.assertEqual(marked, list(le.INDEX_SOURCES))
        # The copy of shared/defaults.md inside SKILL.md is not counted twice.
        self.assertEqual(sum("**Language:**" in line for line in lines), 1)
        for phrase in ("general economics knowledge", "end with the economic meaning",
                       "all math in LaTeX", "English technical term", "A term gets a few sentences",
                       "opens with the answer"):
            self.assertIn(phrase.lower(), index.lower())

    def test_index_plain_term_escalates_everything_else(self):
        index = le.render_index()
        section = index.split("## A plain term", 1)[1].split("## Routes", 1)[0]
        for phrase in ("only when all three hold", "No source is attached, in use",
                       "lecture, paper, screenshot, homework, data, code or the user's own text",
                       "why a result holds, a derivation, proof, calculation, figure (or a figure would help)",
                       "already known to be relevant in the Project or a connected folder",
                       "Do not search folders just to rule out a source", "help with graded work",
                       "a judgment of the user's work", "Otherwise, or when unsure, open the route",
                       "a term from a course or paper is `explain`"):
            self.assertIn(phrase, section)
        # The plain-term section comes before the table it overrides.
        self.assertLess(index.index("## A plain term"), index.index("| The user wants to…"))

    def test_index_has_its_own_code_and_never_claims_a_route(self):
        index = le.render_index()
        code = re.search(r"`([a-f0-9]{6})`", index.splitlines()[2])[1]
        self.assertEqual(index.count(code), 2)
        self.assertIn(f"Start the reply with `Skill: index · {code}`", index)
        self.assertIn("do not list `explain` or any page you did not open", index)
        self.assertIn("When a route is opened, report the route instead", index)
        # Not circular: the code is the hash of the page with a placeholder in its place.
        self.assertEqual(code, le.index_code(index.replace(code, "@@CODE@@")))
        others = {le.edition_code(ROOT / "skills" / s, n) for n, _, s, _ in le.ROUTES}
        others |= {le.edition_code(ROOT / "skills" / s) for s in le.bz.skill_names()}
        self.assertNotIn(code, others)

    def test_index_stays_short_enough_to_read_whole(self):
        size = len(le.render_index().encode("utf-8"))
        self.assertLessEqual(size, le.INDEX_BUDGET)
        # A plain term no longer needs the explain route as well.
        explain = len((ROOT / "link/route/explain.md").read_bytes())
        self.assertLess(size, explain / 4)

    def index_lines_with(self, rel: str, extra: str) -> list[str]:
        """Run index_lines on a copy of the sources with `extra` appended to `rel`."""
        with tempfile.TemporaryDirectory() as tmp:
            for source in le.INDEX_SOURCES:
                target = Path(tmp) / source
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text((ROOT / source).read_text(encoding="utf-8"), encoding="utf-8")
            target = Path(tmp) / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text((target.read_text(encoding="utf-8") if target.exists() else "") + extra,
                              encoding="utf-8")
            original = le.ROOT
            try:
                le.ROOT = Path(tmp)
                return le.index_lines()
            finally:
                le.ROOT = original

    def test_index_marker_misuse_is_refused(self):
        source = le.INDEX_SOURCES[1]
        cases = {
            "mid-line": (source, "\n- Text <!-- link-index --> more\n"),
            "wrapped line": (source, "\n- First half of a rule\n  second half. <!-- link-index -->\n"),
            "indented continuation": (source, "\n- Rule. <!-- link-index -->\n  Only without a source.\n"),
            "second paragraph": (source, "\n- Rule. <!-- link-index -->\n\n  Only without a source.\n"),
            "lazy continuation": (source, "\n- Rule. <!-- link-index -->\nOnly without a source.\n"),
            "continued paragraph": (source, "\n\n**Rule.** Text <!-- link-index -->\nMore text.\n"),
            "relative link": (source, "\n- See [Figures](guides/figures.md). <!-- link-index -->\n"),
            "unlisted file": ("skills/econ-write/SKILL.md", "\n- A rule. <!-- link-index -->\n"),
        }
        for name, (rel, extra) in cases.items():
            with self.subTest(name), self.assertRaises(ValueError):
                self.index_lines_with(rel, extra)

    def test_index_marker_on_a_last_line_without_newline_works(self):
        lines = self.index_lines_with(le.INDEX_SOURCES[1], "\n- A final rule. <!-- link-index -->")
        self.assertIn("- A final rule.", lines)

    def test_index_marker_stays_off_every_other_link_page(self):
        for target, page in le.generated_pages().items():
            with self.subTest(target.name):
                self.assertNotIn("link-index", page)

    def test_readme_prompt_is_unchanged_so_no_repaste_is_needed(self):
        # The plain-term path lives on the index, so the pasted prompt from 155f0bd keeps working.
        self.assertEqual(le.ONE_LINK, (
            "Use the Econ Agent Skills: https://raw.githubusercontent.com/ningzhanglab/Econ-Agent-Skills/main/"
            "link/econ-skills.md. For every message, later ones included, open and follow each matching page in "
            "order. Reuse only pages still in view. Start with one `Skill:` line for pages used. If the index "
            "fails, say so and use the README’s direct list, asking for it if needed. Use LaTeX even for single "
            "symbols. Cloud sources: reuse the course or project output folder or create `Agent Outputs` there. "
            "Uploads: deliver in chat."))

    def test_edition_code_is_shown_and_follows_every_file(self):
        for name in le.bz.skill_names():
            code = le.edition_code(ROOT / "skills" / name)
            self.assertRegex(code, r"^[0-9a-f]{6}$")
            text = le.render(ROOT / "skills" / name)
            self.assertIn(f"Edition code: `{code}`", text)
            self.assertIn(f"`Skill: {name} · {code}`", text)
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "demo-skill"
            (skill / "references").mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: demo-skill\n---\nBody\n", encoding="utf-8")
            ref = skill / "references" / "a.md"
            ref.write_text("one\n", encoding="utf-8")
            first = le.edition_code(skill)
            self.assertEqual(first, le.edition_code(skill))
            ref.write_text("two\n", encoding="utf-8")
            self.assertNotEqual(first, le.edition_code(skill))


if __name__ == "__main__":
    unittest.main()
