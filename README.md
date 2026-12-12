# Complete Python 3 Bootcamp: notebooks and modernised study notes

My working copy of the course files for the *Complete Python 3 Bootcamp* (by Pierian Data, on Udemy), forked from [Pierian-Data/Complete-Python-3-Bootcamp](https://github.com/Pierian-Data/Complete-Python-3-Bootcamp), plus my own **2026 study notes**.

## 👉 Start with the notes

**[`notes/`](notes/README.md)** has one readable Markdown note per section, with diagrams, cheat-sheet tables, self-checks and tested code. The notes are updated for modern Python (3.13+) and flag where the 2018 notebooks are out of date.

| | |
|---|---|
| 🚀 [Getting started](notes/getting-started.md) | set up Python, uv and Jupyter in 2026 |
| 🗺️ [Notes index & learning path](notes/README.md) | all 18 sections at a glance |
| 🆕 [What's new since 2018](notes/whats-new-since-2018.md) | Python 3.7 → 3.15 in one page |

## Repository layout

```text
.
├── notes/                 ← modernised Markdown study notes (start here)
├── tools/check_notes.py   ← runs every code example in notes/ as a test
├── 00-…/ to 17-…/         ← original course notebooks (Python 3.6 era, 2018)
└── *.ipynb                ← original Jupyter guide and FAQ
```

## Keeping the notes honest

```bash
python3 tools/check_notes.py      # runs every ```python block; exits non-zero on failure
```

## Notes on the original material

- The notebooks date from 2018 (Python 3.6). Most of the code still runs, but some idioms are outdated. See [What's new since 2018](notes/whats-new-since-2018.md).
- The upstream repository has received updates since this fork was taken. Pull them in with:
  `git remote add upstream https://github.com/Pierian-Data/Complete-Python-3-Bootcamp.git && git fetch upstream`
- The course content belongs to its authors. The notes in `notes/` are my own summaries written for study.
