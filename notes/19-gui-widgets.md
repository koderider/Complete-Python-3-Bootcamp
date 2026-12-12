# 19 · Bonus: Interactive Widgets and GUIs

> **Original notebooks:** [`19-Bonus Material - Introduction to GUIs/`](../19-Bonus%20Material%20-%20Introduction%20to%20GUIs/)
> [Index](README.md) · **Previous:** [18 · Milestone 3](18-milestone-3-capstone.md) · **Next:** [Extra · Advanced OOP](extra-advanced-oop.md)

> **Why this note is short:** the original eight notebooks are a widget-by-widget catalogue of **ipywidgets**, which only works inside Jupyter. The API details have changed since (ipywidgets 8 and JupyterLab 4), and the official docs are the better reference. This note gives you the mental model and points you to the right tool.

## The ipywidgets mental model

```mermaid
flowchart LR
    subgraph Kernel["Python kernel"]
        M["widget model<br/>(traitlets: value, min, max…)"]
        CB["your callback<br/>observe() / on_click()"]
    end
    subgraph Browser["Notebook front end"]
        V["widget view<br/>(slider, button…)"]
    end
    M <-- "sync" --> V
    M -- "change event" --> CB
```

```py
# In Jupyter:  pip install ipywidgets
from ipywidgets import interact, IntSlider, Button, VBox, Output
from IPython.display import display

@interact(x=(0, 10), text="hi")            # auto-builds a slider + text box
def show(x, text):
    print(text * x)

slider = IntSlider(value=5, min=0, max=10, description="Level")
out = Output()
def on_change(change):                      # change = {"old": .., "new": .., ...}
    with out:
        out.clear_output()
        print("new value:", change["new"])
slider.observe(on_change, names="value")
display(VBox([slider, out]))
```

| Concept | Remember |
|---|---|
| `interact` / `interactive` | the fastest route from a function to a UI; a tuple becomes a slider, a str becomes a text box, a bool becomes a checkbox, a list becomes a dropdown |
| `observe(callback, names="value")` | react to property changes |
| `link` / `jslink` | keep two widgets in sync, in the kernel or in the browser |
| `layout` vs `style` | `layout` = CSS box properties (width, flex…); `style` = widget-specific looks (colours, description width) |
| containers | `HBox`, `VBox`, `GridBox`, `Tab`, `Accordion` |

## Which GUI tool should you actually use in 2026?

```mermaid
flowchart TD
    Q{"Who uses it, and where?"} -->|"me, inside a notebook"| W["ipywidgets"]
    Q -->|"share a data app in a browser"| S["Streamlit · Gradio · Panel"]
    Q -->|"terminal app"| T["Textual · Rich"]
    Q -->|"desktop app"| D{"needs a polished UI?"}
    D -->|"no, simple tools"| TK["tkinter (built in)"]
    D -->|"yes"| QT["PySide6 (Qt)"]
    Q -->|"a real web product"| WEB["FastAPI/Django back end<br/>+ a JS front end"]
```

```py
# The same "slider → output" idea as a shareable web app (Streamlit):
# app.py   → run with:  uv run streamlit run app.py
import streamlit as st
level = st.slider("Level", 0, 10, 5)
st.write("Value squared:", level ** 2)
```

**Further reading:** the official ipywidgets documentation (its "Widget List" page replaces notebooks 03 and 07), plus the Streamlit and Textual docs.
