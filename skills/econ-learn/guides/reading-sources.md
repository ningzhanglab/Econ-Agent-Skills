# Reading Sources: Files, Images, Word Documents and Page References

Use this when the source is a file rather than pasted text, or when a page or slide number has to be cited.

## Source order

1. The provided lecture slide determines the locally defined model, not a familiar external version.
2. Adjacent pages or equations resolve missing definitions.
3. Standard economics and outside research come after, and are kept apart from the lecture's claims.

## Notation ledger

Keep an internal ledger when the notation is dense:

| Item | Verify |
| --- | --- |
| Choice and state variables | letter, capitals, accents, primes and economic meaning |
| Parameters | names and domain restrictions |
| Timing | $t$ versus $t+1$, primes, leads and lags, dating of shocks |
| Operators | $E$ versus $E_t$, conditional expectations, integrals, gradients, derivatives |
| Indices | agent $i$, group $j$, goods, time and sample observations |
| Equalities | equality, strict or weak inequality, approximation, proportionality |
| Equilibrium concept | planner, competitive, partial or general, static or dynamic, information sets |

When slides use macro aliases for symbols, resolve the definitions before asserting notation; leave unresolved aliases as such.

**Re-read every displayed formula against the source before delivering.** In a requested file or a long answer, go through the displayed formulas one by one with the source open and compare symbols, indices, signs and limits. Where a formula differs from the source, restore the source's version, or keep the other and say so beside the formula and in the list of suspected errors. This check is for long derivations and documents that report on a source, not for a one-line answer that quotes a single equation, nor for a handout or study guide, whose aim is understanding: there, quote formulas as written, and an error noticed follows [Study](../tasks/study.md#write-for-understanding).

## Images, PDFs and Word files

- If a PDF extraction loses mathematical layout or a figure's content, use page images or screenshots when the tools permit. Text extraction can corrupt primes, fractions, indices, Greek letters and table layout.
- **Word (`.docx`) notes need the same care:** a plain-text export can drop equations. Equations typed in Word's equation editor are stored as Office Math in the file's `word/document.xml` and the optional [Word equation reader](../scripts/read_docx_math.py) produces a linear reading aid. Check ambiguous notation and any `[UNSUPPORTED MATH]` marker against the rendered original before using it. When a rendered PDF of the same file exists, check a few equations against it. Older embedded equation objects and pasted plots are images (often WMF) and count as unread until they are actually viewed. Handwritten ink the reader marks `[INK]` is pen annotation, not missing math.
- **An equation the reader could not read** (an `[EQUATION OBJECT]` or a WMF/EMF picture of math), in this order:
  1. With code execution, convert the image to PNG (LibreOffice, ImageMagick, Inkscape or similar), look at it, and transcribe it to LaTeX, labeled as transcribed from the image.
  2. With no tools (for example a web chat without code execution) or if conversion fails, ask the student once to save the document as PDF in Word and upload it, then read the rendered equations from the PDF.
  3. Never skip one silently. Until it is read, mark the gap where the equation belongs in any document you write, and list the missing equations by section in the reply.
- A TeX file does not make its linked images visible: inspect `\input`, `\include` and `\includegraphics` targets separately, and record missing ones.
- If reliable inspection is unavailable, state the limitation and avoid falsely precise readings. When the answer depends on the unreadable part, name the page and ask the student for a screenshot of that one page (not the whole deck), and meanwhile teach what is verified. A Word file has no fixed page numbers, so name the section heading instead. Once the screenshot arrives, read the symbols, axes and labels from it and treat it as the source for that page.

How to read and use a figure is in [Figures](figures.md).

## Page and slide references

Cite the lecture page or slide number where it is actually available. Do not guess numbering from file order.

- **When the content was read from TeX, take every cited page number from the rendered PDF,** not from counting frames in the source: the title page, `\maketitle`, overlays and appendix frames all shift the count. Before finishing, check each cited number against the PDF page it names; if no rendered PDF is available, cite the frame title instead of a number.
- When the student asks about "slide 12" without supplying it, explain the general principle only if useful, and say that an exact notation-preserving explanation needs the page.
- If an external model or paper is discussed, make clear it is external, and do not fabricate an exact citation or finding.

## Sources in a cloud drive

- The user's authorized cloud workspace is the source of slides, syllabus, homework, readings, TeX dependencies and diagrams: connected Google Drive when available, or another provider the user names.
- Use file and folder metadata to locate the course version and source. Read the primary pages and the neighboring definitions; a search snippet or an index is not the source.
- For cloud-native Docs, Sheets and Slides use the supported content workflows; for stored PDF, TeX, images and Office files use the supported read or download tools.
- Same-stem `.tex`, `.pdf` and `.docx` files, handout and presenter variants and revisions are handled in [Sources and versions](sources-and-versions.md).
