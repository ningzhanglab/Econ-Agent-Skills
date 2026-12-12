# Literature Search

Turn a question into a ranked, verified reading list. The verification and honesty rules here are adapted from the MIT-licensed [claude-academic-workflow](https://github.com/ericluo04/claude-academic-workflow) `litreview` and `reading-papers` skills.

## Scope first

Before searching, fix:

- the question in one sentence, and the economic object it is about;
- the field and neighboring fields whose vocabulary may differ;
- a time window if the user implies one (read "recent" as the skill's Defaults say);
- whether the user wants breadth (a map of the area) or depth (the five closest papers).

A single-word topic or an unclear field is scoped as the skill's Defaults say.

## Where to search

Use more than one source, because each covers a different slice:

| Source | Good for | Notes |
| --- | --- | --- |
| Crossref (`api.crossref.org`) | Verifying metadata by DOI; published journal articles | Free, no key. Little abstract coverage for some publishers |
| OpenAlex (`api.openalex.org`) | Broad search across journals and working papers, citation counts | Works without a key on a small shared daily budget; the user may supply their own key |
| Semantic Scholar | Search, citation links, related papers | Rate limited without a key; omits some abstracts by publisher request |
| RePEc / IDEAS, EconPapers | Economics working papers and journals, JEL codes | Best economics-specific coverage of working papers |
| NBER, SSRN, CEPR, IZA, central-bank and Fed working-paper series | Recent and unpublished work | Note the version; numbers often change before publication |
| Google Scholar | Wide recall, "cited by" chains | Results cannot be fetched reliably by an agent; use it through the user or for spot checks |
| Journal sites (AEA, Econometric Society, Oxford, Chicago, Elsevier) | Published versions, data and code appendices | Often paywalled; abstracts usually readable |
| The user's library (Zotero, a `.bib` file, a folder of PDFs) | What they have already read | Check it first when available |

Use whichever of these the environment can reach. If a source fails or is unreachable, continue with the others and report the gap.

## Query design

- Write two to four queries per topic, not one. Keep substantive nouns, drop filler, and spell out acronyms ("difference-in-differences", not only "DiD").
- Vary vocabulary across fields: labor economists, macroeconomists, finance and IO often name the same object differently.
- Add a JEL-code or venue pass when the topic has a clear home field, and a working-paper pass for recent work.
- From the two or three most relevant papers, follow citations backward (what they cite) and forward (who cites them).
- If results are dominated by one subfield, the query is inheriting its vocabulary; rewrite and merge.
- Papers you already know of may be used as **search seeds**: look each one up by title and keep it only if a source confirms it. Say in the coverage line that some entries came from seed lookups rather than open search.
- Sort by citation count only together with a title or abstract filter (for OpenAlex, `filter=title.search:…` or `title_and_abstract.search:…`). A free-text search sorted by citations returns highly cited papers from other fields.

## Screen

Merge duplicates across queries and sources by DOI, then by normalized title; one article can have two DOIs (a publisher DOI and a JSTOR `10.2307/…` DOI), so always apply the title step. Working-paper and published versions of one paper are one entry: cite the published version and note the working-paper version if it differs.

Score each paper once for relevance to the user's question:

- **5:** directly answers the question; would be cited in the introduction.
- **4:** closely related; would be cited in the paper.
- **3:** adjacent; worth knowing.
- **2:** tangential; include only if the user wants breadth.
- **1:** false positive; drop.

Return what clears the bar. A short honest list is better than a padded one.

## Verify every reference

Before any paper reaches the user:

1. Confirm it exists through an identifier (DOI, arXiv id, RePEc handle, NBER number) or a source record.
2. Check authors' surnames, year, title, venue, volume and pages against that record. Use the canonical values and note any correction.
3. Build BibTeX only from the record. Leave out a field rather than guess it.
4. If no source confirms it, keep it only if the user supplied it, and label it **UNVERIFIED** with the reason.

Common cases in economics:

- **Online, print and volume years differ.** Cite the year of the volume or issue the paper appeared in, as the journal's own page shows it. Crossref dates are evidence, not the answer: an issue may be dated online a year earlier, and a January issue may carry a late-December print date (QJE 137(1), the 2022 volume, has a Crossref print date of 24 December 2021 and no 2022 date). Note the other year if sources report it.
- **Aggregators report another version's year.** OpenAlex and Semantic Scholar sometimes give the year of the first working paper or merge versions (one REStud 2022 article appears in OpenAlex as 2018). Take the year, volume and pages from Crossref or the publisher, not from an aggregator.
- **The published version is missing.** Crossref and OpenAlex sometimes index only the working paper, or a later comment and reply, for a well-known journal article (Card and Krueger's 1994 AER article is one). Before citing the working paper, check RePEc/IDEAS, JSTOR or the journal's site for the published version.
- **The journal was renamed.** Journals change names (*Industrial and Labor Relations Review* is now *ILR Review*). A venue that differs from the record is not by itself an error; report it and let the user choose.
- **A record is incomplete.** Some records lack authors or pages (handbook chapters often do). Use a record of the same version and cite it. Leave missing fields unverified rather than copying a working paper’s pages or dates into a journal citation.
- **Older work has no DOI.** Classic book chapters, conference volumes and pre-1990s working papers may have no DOI and weak database coverage. Check RePEc/IDEAS, the publisher's catalogue or a library catalogue; if none confirms the details, apply step 4 above.

The [reference checker](../scripts/verify_references.py) looks up the DOI in Crossref and compares the title, year, first author, volume and pages when available. Check the remaining authors and any unresolved fields against the record. Run it from this skill's folder:

```text
python3 scripts/verify_references.py --doi 10.1257/aer.20190623
python3 scripts/verify_references.py --bib references.bib
```

Check that each DOI is public before lookup. The script screens common DOI formats locally but cannot detect private text disguised as an identifier. It reports PASS, WARN (a field differs or cannot be checked), FAIL (no record or the title does not match), SKIP (missing or unsupported DOI format, or an empty bibliography) or ERROR (a lookup, file read or BibTeX parse failed). Report notes under PASS too, including a different venue or a possible volume year after a late-December print date. Exit status is 2 for any ERROR, 1 for any FAIL otherwise, and 0 otherwise. Expand macros and concatenated fields before checking them. Check unchecked entries by hand and report their status.

Before calling a FAIL entry fabricated, search its title and authors: a mistyped DOI and a non-existent paper both fail. Report "the DOI is wrong; the paper exists as …" or "no paper with this title and authors was found in these sources; it may be fabricated". Check entries without a DOI field by field: a source may confirm the authors and title but not the edition or year, and the report should say exactly which fields were confirmed. Do not edit the user's file unless asked; list the corrections instead.

Citation counts differ across sources. Name the source of any count, and never mix sources in one column.

## Read

- Read the most relevant papers as far as access allows: the introduction, the identification or model section and the main results, at least.
- Record the [version and reading coverage](../SKILL.md#guarantees).
- When only the abstract is accessible, summarize it at that coverage.
- Check that an "abstract" is one. Database abstract fields sometimes hold only a publication line ("Published in volume 90, issue 5 …") or text from another version. Say where the abstract came from (publisher, Crossref, OpenAlex, a working-paper page); if it is not the authors' abstract, or its version is unclear, say so or label the paper metadata only.
- If some pages are missing or unreadable, name the coverage you actually obtained. Ask before downloading files when the environment requires it.

## Reading-list format

Use the ranking in the skill's Defaults. For each paper:

```text
[n] Relevance 5 · Authors (Year). Title. Venue. DOI or identifier.
    Verified: Crossref (or source) · Read: selected sections read (Introduction, §3, §5) · Version: published / working paper
    Claim: what the paper finds, in your own words, with the key magnitude if read.
    Approach: data and identification, or model, in one line.
    Bears on the question: one or two sentences.
    Limits: the main caveat a referee would raise (your assessment).
```

Close with a coverage line: which sources were searched, which failed or were unreachable, the date of the search, and what the user could do to close any gap (for example, check a paywalled journal through their library).

## When nothing turns up

Relax the search in order: widen the time window, shorten the query to its two strongest terms, then drop venue filters. If there is still nothing, say what was tried and ask for a seed paper. Never offer a plausible-sounding paper to fill the space.
