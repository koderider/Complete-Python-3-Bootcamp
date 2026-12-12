# Getting Started (2026 setup)

> A modern companion to the course's `Jupyter (iPython) Notebooks Guide.ipynb`.
> [Index](README.md) · **Next:** [00 · Objects](00-objects-and-data-structures.md)

## Three ways to run the course material

```mermaid
flowchart TD
    Q{"What do you want?"} -->|"zero install, just try it"| C["Browser notebook<br/>Google Colab or GitHub Codespaces"]
    Q -->|"a proper local setup (recommended)"| L["uv + VS Code or JupyterLab"]
    Q -->|"a data-science bundle"| A["Anaconda / Miniforge"]
```

### Recommended local setup (Windows, macOS, Linux)

```bash
# 1. Install uv (a fast Python & package manager): see https://docs.astral.sh/uv/
# 2. Get the repo
git clone https://github.com/koderider/Complete-Python-3-Bootcamp.git
cd Complete-Python-3-Bootcamp

# 3. Create a project environment with a modern Python and Jupyter
uv python install 3.13
uv venv --python 3.13
uv pip install jupyterlab ipywidgets pytest requests beautifulsoup4 pillow pypdf send2trash

# 4. Open the notebooks
uv run jupyter lab
```

In **VS Code**: install the *Python* and *Jupyter* extensions, open the folder, open any `.ipynb` file, and choose the `.venv` kernel in the top-right corner.

## Notebook essentials

| Action | Keys (command mode: press `Esc` first) |
|---|---|
| Run the cell and move down | `Shift+Enter` |
| Run the cell and stay | `Ctrl+Enter` |
| Insert a cell above / below | `A` / `B` |
| Delete a cell | `D`, `D` |
| Change a cell to Markdown / code | `M` / `Y` |
| Autocomplete | `Tab` |
| Show docs for the name under the cursor | `Shift+Tab` (Jupyter) · hover (VS Code) |
| Stop a runaway cell | the ■ button, or *Kernel → Interrupt* |
| Start fresh (clear all variables) | *Kernel → Restart* |

```mermaid
flowchart LR
    Cell1["cell 1: x = 1"] --> K[("kernel memory<br/>x = 1")]
    Cell3["cell 3: print(x)"] --> K
    Cell2["cell 2 (deleted)<br/>x = 99"] -. "still in memory<br/>until restart!" .-> K
```

> ⚠️ **Hidden state is the #1 notebook bug.** Cells can run in any order, and deleted cells leave their variables behind in memory. Before you trust a result, use *Restart & Run All*.

## Notebook vs script: when to switch

| Use a notebook for | Use a `.py` file for |
|---|---|
| exploring, learning, plotting | anything you'll run again, schedule or share |
| step-by-step explanations | code that needs tests, version control diffs or imports |

## FAQ

**I get `ModuleNotFoundError`.** The package isn't installed in the environment your kernel uses. Run `uv pip install <name>`, or in a notebook cell `%pip install <name>` (which installs into the current kernel).

**Most notebooks say Python 3.6 in their metadata. Does that matter?** That's just the version they were last run with. Nearly everything still runs on 3.13. Where the old idioms are outdated, the [notes](README.md) flag it with **"Outdated in the original"**, and [What's new since 2018](whats-new-since-2018.md) lists every change.

**Where's the video course?** These notes are standalone study notes. The original course is by Pierian Data; see the main [README](../README.md).
