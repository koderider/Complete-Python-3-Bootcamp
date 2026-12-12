# 14 · Working with Images (Pillow)

> **Original notebooks & sample images:** [`14-Working-with-Images/`](../14-Working-with-Images/)
> [Index](README.md) · **Previous:** [13 · Web scraping](13-web-scraping.md) · **Next:** [15 · PDFs & CSV](15-pdfs-and-spreadsheets.md)

**Pillow** (imported as `PIL`) is the standard Python library for opening, editing and saving images.

```bash
pip install pillow        # the package is "pillow", but you import PIL
```

## Coordinates: the origin is top-left

```text
(0,0) ──────────── x grows → ───────── (width,0)
  │      crop box = (left, upper, right, lower)
  │        ┌──────────────┐
  y        │  (100, 50)   │
  grows    │              │
  ↓        └──────────────┘ (300, 200)
(0,height)
```

## The core operations

The example builds its own image in memory so it runs anywhere. With the course files, use `Image.open("14-Working-with-Images/example.jpg")`.

```python
from io import BytesIO
from PIL import Image

img = Image.new("RGB", (400, 300), color=(30, 120, 200))   # stands in for Image.open(path)
assert img.size == (400, 300) and img.mode == "RGB"
width, height = img.size

box = (100, 50, 300, 200)                    # left, upper, right, lower
cropped = img.crop(box)
assert cropped.size == (200, 150)            # right - left, lower - upper

canvas = img.copy()                          # paste changes an image IN PLACE, so copy first
canvas.paste(im=cropped, box=(0, 0))

small = img.resize((200, 150), Image.Resampling.LANCZOS)   # high-quality downscale
thumb = img.copy(); thumb.thumbnail((128, 128))            # keeps the aspect ratio, in place
assert thumb.size == (128, 96)

rotated = img.rotate(90, expand=True)        # expand=True grows the canvas to fit
assert rotated.size == (300, 400)

pixel = img.getpixel((10, 10))
assert pixel == (30, 120, 200)

buffer = BytesIO()
small.save(buffer, format="PNG")             # in real code: small.save("out.png")
assert buffer.tell() > 0
```

| Operation | Method | Returns a new image? |
|---|---|---|
| open / create | `Image.open(path)`, `Image.new(mode, size, color)` | ✅ |
| crop | `img.crop((l, u, r, b))` | ✅ |
| resize | `img.resize((w, h))` | ✅ |
| thumbnail | `img.thumbnail((max_w, max_h))` | ❌ changes it in place |
| rotate / flip | `img.rotate(deg, expand=True)`, `img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)` | ✅ |
| paste | `img.paste(other, box, mask)` | ❌ changes it in place |
| transparency | `img.putalpha(0–255)` | ❌ changes it in place |
| convert mode | `img.convert("RGBA")`, `img.convert("L")` (greyscale) | ✅ |
| save | `img.save("out.png")` (the format comes from the extension) | – |

## Transparency and masks (the course exercise)

The course's exercise hides a message in an image. The trick is to overlay a second, semi-transparent image on top of it. **Alpha** is the opacity channel: 0 is invisible and 255 is solid.

```mermaid
flowchart LR
    A["base image<br/>word_matrix.png"] --> R["resize mask to match<br/>mask.resize(base.size)"]
    M["mask image<br/>mask.png"] --> R
    R --> P["mask.putalpha(128)<br/>50% transparent"]
    P --> O["base.paste(mask, (0, 0), mask)<br/>3rd arg = use mask's alpha"]
    O --> S["hidden message revealed"]
```

```python
base = Image.new("RGB", (100, 100), "white")
mask = Image.new("RGB", (50, 50), "red").resize(base.size)   # make the sizes match first
mask.putalpha(128)                                           # adds an alpha channel → RGBA
base.paste(mask, (0, 0), mask)                               # mask as its own transparency mask
assert base.getpixel((50, 50)) == (255, 127, 127)            # red blended over white
```

> **Outdated in older tutorials:** `Image.ANTIALIAS` was **removed** in Pillow 10 (2023). Use `Image.Resampling.LANCZOS`. Similarly, `Image.FLIP_LEFT_RIGHT` is now `Image.Transpose.FLIP_LEFT_RIGHT`.

## Batch processing: a practical pattern

```py
from pathlib import Path
from PIL import Image

src, out = Path("photos"), Path("thumbs")
out.mkdir(exist_ok=True)
for path in src.glob("*.jpg"):
    with Image.open(path) as im:          # `with` closes the file handle
        im.thumbnail((800, 800))
        im.save(out / path.name, quality=85, optimize=True)
```

**Beyond Pillow:** OpenCV (`opencv-python`) for computer vision; `scikit-image` for scientific image analysis; NumPy (`np.asarray(img)`) to treat pixels as arrays.
