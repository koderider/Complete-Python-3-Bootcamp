# Complete Python 3 Bootcamp: notebooks and modernised study notes

My working copy of the course files for the *Complete Python 3 Bootcamp* (by Pierian Data, on Udemy), refreshed from [Pierian-Data/Complete-Python-3-Bootcamp](https://github.com/Pierian-Data/Complete-Python-3-Bootcamp) (upstream commit `ed69ec6`, 2025-06-24), plus my own **2026 study notes**.

Course files: Copyright © Pierian Data Inc.

## 👉 Start with the notes

**[`notes/`](notes/README.md)** has one readable Markdown note per section, with diagrams, cheat-sheet tables, self-checks and tested code. The notes are updated for modern Python (3.13+) and flag where the course notebooks are dated.

| | |
|---|---|
| 🚀 [Getting started](notes/getting-started.md) | set up Python, uv and Jupyter in 2026 |
| 🗺️ [Notes index & learning path](notes/README.md) | all 20 sections plus extras at a glance |
| 🆕 [What's new since 2018](notes/whats-new-since-2018.md) | Python 3.7 → 3.15 in one page |

## Repository layout

```text
.
├── notes/                 ← modernised Markdown study notes (start here)
├── tools/check_notes.py   ← runs every code example in notes/ as a test
├── 00-…/ to 19-…/         ← course notebooks and sample files (Pierian Data, 2025 version)
├── Jupyter (iPython) Notebooks Guide.ipynb
└── Pierian_Data_Logo.png
```

## Keeping the notes honest

```bash
python3 tools/check_notes.py      # runs every ```python block; exits non-zero on failure
```

## Notes on the original material

- The course folders are a straight copy of upstream (minus Jupyter checkpoint and bytecode files). To refresh them again, copy the upstream tree over the numbered folders. Don't edit the notebooks here; put your own material in `notes/`.
- Most notebooks were last run on Python 3.6, so some idioms are dated. See [What's new since 2018](notes/whats-new-since-2018.md).
- Two sections from the 2018 course (Advanced OOP, Parallel Processing) were dropped upstream. Their notes are kept as extras, and the old notebooks remain in this repo's git history (commit `c2407e5`).
- The course content belongs to its authors. The notes in `notes/` are my own summaries written for study.
