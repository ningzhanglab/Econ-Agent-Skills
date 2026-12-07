# Deliver a File

Use this only when the user asks to create, export or save a file. An ordinary question is answered in chat and creates nothing.

## Defaults

- **Format:** with no format named, a matching editable `.tex` and compiled `.pdf` with the same informative base name, for example `Macro_Lecture08_Notes.tex` and `Macro_Lecture08_Notes.pdf`. A format the user names replaces this: `.md`, `.docx`, a spreadsheet, an image or a Google Doc as asked; "PDF only" delivers the PDF; "LaTeX source only" delivers the `.tex`.
- **Destination:** a place the user or the chat setup names; otherwise `Agent Outputs` in the course or project folder on a cloud drive, one `<Topic>_Agent_Outputs/` on the user's computer, or the chat itself (below).
- **Never overwrite silently:** if the filename exists, use a versioned name or follow an explicit update instruction.

## Find the destination before writing

Source files stay in the user's own folders, and outputs never go to a public repository.

1. Use a folder, link or ID the user or the chat setup gives.
2. **Reuse what exists.** Before creating a folder, look in the course or project folder for an output folder already made for it, including one named a little differently (for example `Agent output/` or `Macro_Agent_Outputs/`). Put new files there, in its existing subfolders where they fit, and name the folder you used in the reply.
3. Otherwise, with sources on a connected cloud drive, use or create `Agent Outputs` inside their course or project folder.
4. Otherwise, with files on the user's own computer, use or create one `<Topic>_Agent_Outputs/`, where `<Topic>` is a few words:
   - **A course or project folder** (the folder holding the course's or project's own files, such as the syllabus, lecture folders or the main paper; not merely where the session started): at its root, named after the course or project, for all of its outputs, learning logs and course state included, even when the sources sit in subfolders.
   - **A lone source file:** in that file's folder, named after the paper or document.
   - **No source file:** in the current working folder, named after the subject.

   Reuse an existing folder for that topic rather than starting a second one. Figures and other supporting files go inside it.
5. With no folder to write to (for example, files uploaded to a chat), give the file in the chat and do not claim it was saved anywhere. Ask one targeted question only when a saved file is expected and the place is unclear. Never put files in an unrelated folder.

## Write the TeX

- Start from the skill's own template and keep it simple: conventional structure, normal margins, the needed math packages, and `graphicx`, TikZ or PGFPlots when a useful figure needs them. Avoid decoration, not genuine economic visuals.
- Keep the source's mathematical notation exactly, including primes, expectations, indices and sign conventions. Outside examples are labeled and mapped.
- **Figures sit beside the text that explains them.** In a document (slides place figures by frame), put each `figure` environment right after the paragraph that first discusses it, with `[H]` from the `float` package or `[!htbp]`, so LaTeX does not float it to another section. Do not refer to a figure from a section far from it.
- A substantial document gets a table of contents when it helps navigation; no length or chapter structure is imposed.
- **Language:** English unless the user asks for another language, whatever language the chat is in.
- **Chinese text** needs a Unicode setup: `ctexart` (or `ctexbeamer` for slides) with XeLaTeX. A plain Latin class with PDFLaTeX is not enough. If the fonts or packages are missing, report it; never drop the characters, show boxes, or present an uncompiled PDF.

## Keep the bundle reproducible

A `.tex` that compiled once can still be unusable if it points to figures or subfiles that lived only in a temporary build directory.

- Keep figures in a stable folder beside the `.tex` and cite them by relative path. No absolute temporary paths, unexplained network links or missing macro files.
- Deliver every file the `.tex` needs through `\input`, `\include` and `\includegraphics`.
- The [bundle checker](../scripts/check_tex_bundle.py) follows literal `\input`, `\include` and `\includegraphics`. Use `--build-pdf` for a fresh PDF, following the overwrite default above. Use `--compile` to compare an existing PDF's pages with a clean build. It needs Poppler when PDF bytes differ. Check PDF links separately. Unsupported dependencies such as bibliographies or `\graphicspath` need a clean manual build.
- Download the bundle to a separate directory with its relative paths intact. Run `check_tex_bundle.py LOCAL.tex --verify-copy DOWNLOAD_DIR` to compare the source, PDF and static dependencies with the checked local bundle by SHA-256. Check other attachments separately. Without a checked baseline, use `--compile` on the download or compare after a clean manual build.

## Compile and check

1. Compile with an engine that is actually available: `latexmk -pdf` or `pdflatex` for Latin text, `xelatex` when Unicode or Chinese needs it, with enough passes to resolve references.
2. Re-read each displayed formula against its source before treating the document as final; a study guide or learning handout instead quotes formulas as written, without a formula-by-formula re-check.
3. Confirm that compilation succeeded and that math, figures, fonts and references render, and that each figure landed on the page of the paragraph that discusses it or the next page. Look at the rendered pages when possible, especially Greek symbols, subscripts, tables and Chinese text; a file that merely exists is not checked. Fix problems and recompile.
4. If compilation cannot run or fails, do not claim the PDF exists. Deliver the `.tex` if feasible and say why the PDF was not produced, what remains unverified and which dependency is missing.

## Upload and verify (a cloud folder)

When the destination is a cloud folder:

1. If the file was created locally first, the local copy is intermediate, not the delivery.
2. Before promising cloud delivery, confirm the host has a real way to hand a generated file to the provider, not only local file generation. Upload with an actual supported tool; never fabricate a file reference, ID or URL.
3. Verify every resulting file by metadata or folder read-back: name, file ID, type and parent folder. For the default pair, confirm both `.tex` and `.pdf` are present and return both links, and state the folder. A source-only `.tex` is not a compiled PDF.
4. If access or upload fails, or the destination cannot be resolved, say exactly what was and was not saved. If only one of the pair uploads, delivery is incomplete: report which file succeeded and which failed, and do not delete or overwrite the uploaded one without authorization.

## Permissions and privacy

Never make the user's files public, change sharing, or delete or move original source files without explicit permission. Respect a course's own sharing rules: when a syllabus restricts reposting course materials or uploading them to outside services, keep every output that reproduces course content private, and mention the rule to the user once when it bears on what they asked for; whether to use the materials with an assistant is their decision. A skill describes behavior; it cannot itself grant cloud access or upload rights.
