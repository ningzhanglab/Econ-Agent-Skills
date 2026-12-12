# Where Requested Files Go

Applies to every skill in this repository: `econ-learn`, `econ-present`, `econ-write`, `econ-research` and `econ-analysis`. An ordinary chat answer creates no file. The rule the agent follows is in each skill's Defaults and its [Deliver a file](skills/econ-learn/tasks/deliver-file.md) task; this page explains it.

## Local files

When the agent works with files on the user's own disk, requested files go in one folder named `<Topic>_Agent_Outputs/`, where `<Topic>` is a few words:

- **A course or project folder:** at its root, named after the course or project, for all of its outputs (learning logs and course state included), even when the sources sit in subfolders.
- **A lone source file:** in that file's folder, named after the paper or document.
- **No source file:** in the current working folder, named after the subject.

Figures and other supporting files go inside it, and later outputs on the same topic reuse it. For `econ-write`, an explicit request to edit a named local file targets that file. Keep a backup unless overwriting was authorized. Supplying a file for review alone never authorizes an edit.

```text
ECONS509/                         Downloads/
├── lecture/                      ├── Nature Climate Change.pdf
├── assignments/                  └── Kotz2021_Agent_Outputs/
└── ECONS509_Agent_Outputs/           ├── Kotz2021_Slides.tex
    ├── L06_Notes.tex                 ├── Kotz2021_Slides.pdf
    ├── L06_Notes.pdf                 └── figures/
    └── Learning Logs/
```

## Web chats

In a chat in the browser or on a phone, the README's chat prompt states this, and the skills' file Defaults say the same, so a setup without the prompt behaves alike:

- **Sources from a connected cloud drive:** requested files go in `Agent Outputs` inside the course or project folder the sources come from (an output folder already there for that course is reused, even if named a little differently), and are checked by read-back, as [Deliver a file](skills/econ-learn/tasks/deliver-file.md) describes.
- **Uploaded files:** no output folder is needed; requested files are given in the chat. The skills also fall back to this whenever there is no folder to write to, so a setup without the README prompt behaves the same way.

## Always

- A place the user names overrides the default.
- Documents are written in English unless the user asks for another language; chat replies follow the user's language.
- With no format named, files come as a matched `.tex` and compiled `.pdf`.
- Nothing is overwritten silently, and nothing private goes anywhere public: course material, learning logs and course state never enter this repository.

## Historical logs

Past dated logs mention older conventions (`outputs/`, then a required cloud folder named exactly `Agent Outputs` with near-miss checks). They are historical records, superseded by this page; preserve them unchanged.
