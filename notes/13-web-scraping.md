# 13 · Web Scraping

> **Original notebooks:** [`13-Web-Scraping/`](../13-Web-Scraping/)
> [Index](README.md) · **Previous:** [12 · Advanced modules](12-advanced-modules.md) · **Next:** [14 · Images](14-working-with-images.md)

**Web scraping** means downloading web pages and extracting data from their HTML. The two standard tools: `requests` fetches the page, and `beautifulsoup4` (`bs4`) parses it.

```bash
pip install requests beautifulsoup4      # or: uv add requests beautifulsoup4
```

## How it fits together

```mermaid
sequenceDiagram
    participant You as Your script
    participant Site as Web server
    You->>Site: GET /robots.txt (am I allowed?)
    You->>Site: GET /page (requests.get)
    Site-->>You: HTML text
    You->>You: BeautifulSoup(html, "html.parser")
    You->>You: soup.select("css selector")
    You->>You: clean the data → CSV / JSON / database
```

## Rules before you scrape ⚖️

| Check | Why |
|---|---|
| Is there an **API** or a downloadable dataset? | it's faster, more stable and explicitly allowed. Always prefer it |
| The site's **Terms of Service** and `robots.txt` | some sites forbid scraping; respect `Disallow` rules |
| **Rate limit** yourself (`time.sleep(1)` between requests) | don't overload someone else's server |
| Personal data | scraping personal information can breach privacy laws (GDPR etc.) |
| Pages that render with JavaScript | `requests` only sees the raw HTML; you'd need Playwright or Selenium |

Practise on sites built for it: `books.toscrape.com` and `quotes.toscrape.com`.

## HTML in 30 seconds

```text
<div class="book">                     ← tag "div" with class "book"
  <h3><a href="/b/1" title="Dune">Dune</a></h3>   ← attribute values: href, title
  <p class="price">£12.50</p>
  <p class="star-rating Three"></p>   ← an element can have several classes
</div>
```

| CSS selector | Selects |
|---|---|
| `p` | every `<p>` tag |
| `.price` | elements with class `price` |
| `#main` | the element with `id="main"` |
| `div.book h3 a` | an `<a>` inside an `<h3>` inside `div.book` |
| `div.book > p` | `<p>` elements that are **direct** children |
| `a[href]` | `<a>` tags that have an `href` attribute |

## Parsing with BeautifulSoup

The examples below parse an HTML string, so they run offline. With a real site, the HTML comes from `requests.get(url).text`.

```python
from bs4 import BeautifulSoup

html = """
<html><head><title>Book shop</title></head><body>
  <div class="book"><h3><a href="/b/1" title="Dune">Dune</a></h3>
    <p class="price">£12.50</p><p class="star-rating Three"></p></div>
  <div class="book"><h3><a href="/b/2" title="Emma">Emma</a></h3>
    <p class="price">£8.99</p><p class="star-rating Five"></p></div>
  <img src="/img/logo.png" alt="logo">
</body></html>
"""

soup = BeautifulSoup(html, "html.parser")
assert soup.title.get_text() == "Book shop"

books = []
for card in soup.select("div.book"):
    link = card.select_one("h3 a")
    books.append({
        "title": link["title"],                                   # attribute access
        "url": link["href"],
        "price": float(card.select_one(".price").get_text().lstrip("£")),
        "stars": card.select_one(".star-rating")["class"][1],     # the second class name
    })

assert books[0] == {"title": "Dune", "url": "/b/1", "price": 12.5, "stars": "Three"}
assert [b["title"] for b in books if b["stars"] == "Five"] == ["Emma"]
assert soup.select_one("img")["src"] == "/img/logo.png"
```

| Method | Returns |
|---|---|
| `soup.select("css")` | a list of every match |
| `soup.select_one("css")` | the first match, or `None` |
| `el.get_text(strip=True)` | the text inside the element |
| `el["href"]` / `el.get("href")` | an attribute value (`.get` returns `None` if it's missing) |
| `soup.find("tag", class_="x")` / `find_all` | the older API, still common in tutorials |

## Fetching real pages, politely

```py
import time
from urllib.parse import urljoin

import requests

BASE = "https://books.toscrape.com/catalogue/page-{}.html"
session = requests.Session()
session.headers["User-Agent"] = "learning-scraper/1.0"

titles, page = [], 1
while True:
    resp = session.get(BASE.format(page), timeout=10)
    if resp.status_code == 404:            # past the last page: stop
        break
    resp.raise_for_status()                # raise on any other HTTP error
    soup = BeautifulSoup(resp.text, "html.parser")
    titles += [a["title"] for a in soup.select("article.product_pod h3 a")]
    page += 1
    time.sleep(1)                          # be polite

# Download an image: build the absolute URL, then write the bytes
img_url = urljoin("https://books.toscrape.com/", soup.select_one("img")["src"])
with open("cover.jpg", "wb") as f:
    f.write(session.get(img_url, timeout=10).content)
```

> **Modern additions to the course's approach:**
> - Always pass `timeout=`. Without it, a hung server hangs your script forever.
> - Use a `Session` to reuse connections, and call `raise_for_status()` to catch errors early.
> - Loop until you get a 404 (or until there's no "next" link) instead of hard-coding the number of pages. The course shows both approaches.
> - For pages built by JavaScript, use **Playwright** (`page.goto(url); page.content()`). For large crawls, use **Scrapy**.

## Exercise ideas (from the course, reworded)

1. Grab every author name on the first page of `quotes.toscrape.com` (as a set, so no duplicates).
2. Collect every quote on that page.
3. Find the "Top Ten tags".
4. Loop through all the pages and collect every unique author.

<details><summary>Solution sketch for 4</summary>

```py
authors, page = set(), 1
while True:
    soup = BeautifulSoup(requests.get(f"https://quotes.toscrape.com/page/{page}/", timeout=10).text, "html.parser")
    found = {a.get_text() for a in soup.select(".author")}
    if not found:                # an empty page means we're past the end
        break
    authors |= found
    page += 1
```
</details>
