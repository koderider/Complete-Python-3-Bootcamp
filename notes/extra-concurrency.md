# Extra · Concurrency: Threads, Processes and asyncio

> **Extra: not in the current course.** Pierian Data dropped this section from its newer course. This note is kept because the topic still matters. The 2018 notebook is still available in this repo's [history](https://github.com/koderider/Complete-Python-3-Bootcamp/tree/c2407e5f71f48d23e029eb66d0beb366bcb0e3c9/17-Parallel%20Processing).
> [Index](README.md) · **Previous:** [Extra · Advanced OOP](extra-advanced-oop.md) · **Next:** [What's new since 2018](whats-new-since-2018.md)

> **Rewritten, not just refreshed.** The 2018 notebook used `multiprocessing.dummy`, a manual `Pool()`/`close()`/`join()`, and scrapes sites over plain `http://`. Three things have changed since: `concurrent.futures` became the standard high-level API, `asyncio` matured, and Python 3.13 and 3.14 introduced a **free-threaded build without the GIL**.

## Concurrency vs parallelism

```text
Concurrency: 1 core, tasks take turns     Parallelism: 2 cores, tasks run at once

core 1 │ A A │ B B │ A A │ B B │            core 1 │ A A A A A A A A │
       └─────────────────────────▶ time     core 2 │ B B B B B B B B │
                                                   └─────────────────▶ time
Wins when tasks mostly WAIT (I/O)          Wins when tasks mostly COMPUTE (CPU)
```

## The GIL in one paragraph

In standard CPython, the **Global Interpreter Lock** lets only one thread run Python bytecode at a time. Threads still help with **I/O-bound** work, because the GIL is released while a thread waits on the network or disk. They **don't** speed up **CPU-bound** pure-Python code, so for that you need processes. From 3.13 there's an optional **free-threaded build** (`python3.13t`, officially supported from 3.14) that removes this limit, but some C-extension libraries may not support it yet. Check before relying on it.

## Which tool?

```mermaid
flowchart TD
    Start{"What's the bottleneck?"} -->|"waiting: network, disk, DB<br/>(I/O-bound)"| IO{"How many tasks?<br/>Async libraries available?"}
    Start -->|"computing: maths, parsing<br/>(CPU-bound)"| CPU{"Can a library do it in C?<br/>(NumPy, Polars, DuckDB)"}
    IO -->|"tens, sync libraries"| TP["ThreadPoolExecutor"]
    IO -->|"hundreds+, async libraries"| AIO["asyncio"]
    CPU -->|yes| VEC["vectorise: often 10–100× faster<br/>than any pool"]
    CPU -->|no| PP["ProcessPoolExecutor<br/>(or threads on free-threaded 3.14t)"]
```

| | Threads | Processes | asyncio |
|---|---|---|---|
| Best for | I/O with blocking libraries | CPU-heavy pure Python | massive I/O concurrency |
| Memory | shared (watch out for races) | separate (data is pickled across) | shared, single thread |
| Start-up cost | low | high | very low |
| Gotcha | the GIL (standard build) | needs the `if __name__ == "__main__":` guard | one blocking call stalls everything |

## I/O-bound: `ThreadPoolExecutor`

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def fetch(url: str) -> tuple[str, int]:
    time.sleep(0.1)                         # stands in for a network call (e.g. httpx.get)
    return url, 200

urls = [f"https://example.com/page/{i}" for i in range(10)]

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=10) as pool:       # `with` = automatic shutdown
    results = dict(pool.map(fetch, urls))              # results come back in input order
elapsed = time.perf_counter() - start

assert len(results) == 10 and elapsed < 0.5            # ~0.1 s instead of ~1 s run one by one

with ThreadPoolExecutor() as pool:                     # or handle each result as it finishes
    futures = [pool.submit(fetch, u) for u in urls]
    for fut in as_completed(futures):
        url, status = fut.result()                     # re-raises any exception from the worker
```

## CPU-bound: `ProcessPoolExecutor` (the course's Monte Carlo π, modernised)

```py
# estimate_pi.py — run as a script; process pools need the __main__ guard
import random
from concurrent.futures import ProcessPoolExecutor

def hits_in_circle(n: int) -> int:
    rng = random.Random()                  # a separate RNG per process
    return sum(rng.random() ** 2 + rng.random() ** 2 <= 1 for _ in range(n))

if __name__ == "__main__":
    N, workers = 10_000_000, 8
    with ProcessPoolExecutor(max_workers=workers) as pool:
        inside = sum(pool.map(hits_in_circle, [N // workers] * workers))
    print(f"pi ≈ {4 * inside / N:.5f}")
```

```python
# Single-process baseline: always measure this before reaching for a pool
import random
rng = random.Random(0)
n = 200_000
inside = sum(rng.random() ** 2 + rng.random() ** 2 <= 1 for _ in range(n))
assert abs(4 * inside / n - 3.14159) < 0.02
# Vectorised with NumPy (often beats a process pool outright):
#   x, y = np.random.rand(2, N); pi = 4 * np.mean(x*x + y*y <= 1)
```

> **More workers isn't always better (Amdahl's law).** Speed-up is capped by the part of the work that must run serially, plus the overhead of starting processes and pickling data. Measure, starting with `workers = os.cpu_count()`.

## asyncio: thousands of waits on one thread

```python
import asyncio

async def fetch(i: int) -> int:
    await asyncio.sleep(0.05)               # a non-blocking wait (an async HTTP call, etc.)
    return i * 2

async def main() -> list[int]:
    async with asyncio.TaskGroup() as tg:   # 3.11+: structured concurrency, cancels siblings on error
        tasks = [tg.create_task(fetch(i)) for i in range(100)]
    return [t.result() for t in tasks]

results = asyncio.run(main())
assert results[:3] == [0, 2, 4] and len(results) == 100   # 100 waits ≈ 0.05 s total
```

| Rule | Why |
|---|---|
| use async libraries (`httpx.AsyncClient`, `asyncpg`, `aiofiles`) | `requests.get()` inside `async def` blocks the whole event loop |
| wrap unavoidable blocking calls in `await asyncio.to_thread(fn, ...)` | moves them off the loop |
| limit concurrency with `asyncio.Semaphore(n)` | avoids hammering servers and hitting rate limits |

## Self-check

1. Your script downloads 500 files. Threads, processes or asyncio?
2. Your script parses 2 GB of JSON in pure Python on a standard (GIL) build. Which tool?
3. Why does `ProcessPoolExecutor` code need `if __name__ == "__main__":`?

<details><summary>Answers</summary>

1. I/O-bound: asyncio if you have async libraries, otherwise a thread pool.
2. CPU-bound: a process pool. Or better, a faster parser (`orjson`) or a columnar engine (Polars/DuckDB).
3. On Windows and macOS (and on Linux from 3.14, where the default start method is no longer `fork`), worker processes re-import your main module. Without the guard, each worker would start its own pool.
</details>
