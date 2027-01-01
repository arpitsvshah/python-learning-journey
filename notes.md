## Night 1
- Installed Python 3.15 using the new Windows install manager
- A Python script runs top to bottom: no Main method or class needed
- f-strings = C# string interpolation ($"...")

## Night 2
- Dynamic typing: variables are labels, but "5" + 3 still fails (no silent conversion)
- input() always returns a string, so convert with int()
- Ternary reads like English: "Yes" if premium else "No"

## Night 3
- list = List<T>, dict = Dictionary, tuple = immutable record, set = HashSet
- Negative indexes: apps[-1] is the last item
- A list of dicts is exactly the shape of JSON from an API
- Set intersection (&) found premium connectors in one line
- nested quotes in f-strings only work since 3.12

## Night 4
- Comprehensions = LINQ: [select for x in source if where]
- Counter() replaced a 4-line counting loop
- enumerate() gives index + item, so no manual i++
- Rule: if a comprehension needs a second read, write a loop instead

## Night 5
- Conventional commits: feat/fix/docs/chore/refactor
- .gitignore keeps __pycache__, .venv and .env out of the repo
- Wrote README + first LinkedIn post (learning in public)

## Night 6
- def name(arg: type = default) -> return_type: same shape as a C# method
- Type hints are NOT enforced at runtime; Pylance (basic mode) gives C#-style warnings
- Never use a list/dict as a default argument: use None (defaults are created once)
- if __name__ == "__main__": is Python's Main()

## Night 7
- try / except / else / finally = try / catch / finally; else runs only if no error
- Catch specific errors (except ValueError), never a bare except
- raise = throw; read a traceback bottom-up (last line = what went wrong)
- with path.open(...) as f: = using, so the file closes automatically
- CSV on Windows needs newline=""; DictReader returns every value as str
- TypedDict gives dicts a typed shape (like a DTO), checked by the editor only
- Don't name variables min/max: they hide the built-in functions
- Chained comparison: if 1 <= n <= 5000 (not possible in C#)
- * in a parameter list forces keyword-only arguments

## Night 8
- Ollama runs LLMs fully locally: no cloud, no API key, data stays on the laptop
- Intel iGPUs are skipped by default; OLLAMA_VULKAN=1 + OLLAMA_IGPU_ENABLE=1 moved qwen3:8b from CPU to GPU
- Result: 8 → 16 tokens/s (about 2× faster); `ollama ps` shows which device is in use
- Env vars are only read at startup: quit from the tray and restart
- Qwen3 "thinks" before answering; think=False gives much shorter answers
- Ollama has a local REST API (port 11434): urllib + json = HttpClient + JsonSerializer

## Night 9
- date.fromisoformat() parses "2026-12-08"; subtracting dates gives a timedelta (.days = TimeSpan.Days)
- f"{name:<20}" pads/aligns text, like C# $"{name,-20}"
- Literal["a", "b"] restricts a parameter to exact strings (Pylance catches typos)
- enumerate(rows, start=2) gives real CSV line numbers for error messages
- x or "default" handles empty strings neatly
- Skipping bad rows with try/except + continue keeps a report running on messy data

## Night 10: Week 2 recap
- "5" + 3 → TypeError (no silent conversion, unlike C# "53")
- list.index(x) raises ValueError; use `x in list` to check existence
- Default args are created once: use None, never [] or {}
- Type hints are for the editor; runtime doesn't enforce them
- Chained comparisons: 1 <= n <= 5000

## Night 11 — venv, pip, requirements.txt, modules & packages

**Environments**
- A venv is a per-project Python + its own packages (like `bin/obj` — rebuilt, never committed). Without one, every project shares one global pile of packages.
- Create: `python -m venv .venv` · Activate: `.venv\Scripts\Activate.ps1` → prompt shows `(.venv)`.
- Creating a venv does **not** activate it. Before `pip install`, check for `(.venv)` or run `python -c "import sys; print(sys.prefix)"` — mine went into global Python once by mistake.
- Use `python -m pip`, not `pip`, so packages go into the Python that's active.
- VS Code: Ctrl+Shift+P → Python: Select Interpreter → `.venv`; new terminals then activate it automatically.
- "Unable to copy ... python.exe" = the venv's python.exe was still running (VS Code had started it). Stop that process, delete `.venv`, create again.

**Dependencies**
- `requirements.txt` = PackageReferences / lock file. `pip freeze` pins the package *and* its dependencies (rich → markdown-it-py, mdurl, pygments).
- `python -m pip install -r requirements.txt` rebuilds the env from scratch, like `dotnet restore`.

**Modules & packages**
- Module = one `.py` file (file name is the namespace). Package = folder with `__init__.py`.
- `__init__.py` + `__all__` define the package's public API, so callers write `from inventory_tools import load_inventory`.
- Relative imports (`from .loader import Resource`) only work when the file runs as part of the package.
  - `python inventory_tools/report.py` → ImportError (no parent package).
  - `python -m inventory_tools.report` → works, but warns if `__init__.py` already imported it (module loaded twice).
  - Clean way: add `__main__.py` (Python's `Program.cs`) and run `python -m inventory_tools`.

**Bits from the challenge**
- `Counter` returns 0 for a missing key (C# `Dictionary` would throw `KeyNotFoundException`).
- `set(a) | set(b)` = all keys from both.
- Sort by several things with a tuple key: `key=lambda o: (-total, o)` → highest total first, then name A→Z.

## Night 12 — classes, @dataclass, duck typing

**Classes**
- `self` is always written as the first parameter (C# `this` is implicit). `__init__` sets the fields. No `new`: call the class, `Environment("PROD")`.
- `@property` = get-only property (`prod.count`, no brackets).
- `__repr__` = debug ToString. Should look like the constructor call: `Environment(name='PROD', region='UK')`.
- `_name` = private by convention only; Python doesn't enforce it.
- `f"{x!r}"` uses repr() instead of str(): strings keep their quotes, so empty strings and stray spaces show up. `f"{x=}"` prints `x='value'`.

**@dataclass (≈ C# record)**
- Generates `__init__`, `__repr__` and `__eq__` from the fields. `frozen=True` = immutable → `FrozenInstanceError` on assignment.
- `frozen` only blocks reassigning a field; a list inside can still be appended to (like `readonly List<T>`).
- Mutable default `= []` → `ValueError` when the class is defined. Use `field(default_factory=list[Resource])` so each object gets its own list (`list[Resource]` instead of bare `list` stops Pylance's "partially unknown" warning).
- `field(repr=False)` hides a field from the repr; `init=False` keeps it out of the constructor.
- If the class defines its own `__repr__`, @dataclass leaves it alone.
- `==` on a dataclass compares values; on a plain class it's reference equality. `is` = ReferenceEquals.

**@classmethod**
- First parameter `cls` = the class itself (`self` = the object). `Resource.from_row(row)` → `cls(...)` builds a new Resource. Like a C# static factory.
- `cls(...)` instead of `Resource(...)` means subclasses get the right type back for free.
- `@staticmethod` gets neither self nor cls: a plain helper inside the class.

**Duck typing + Protocol (≈ interface)**
- Any object with the right method works; classes never declare an interface. "If it quacks like a duck…"
- `class Exporter(Protocol)` describes the shape; Pylance checks it while typing. Python doesn't check it at runtime: a wrong object gives `AttributeError` only when the method is called.
- `...` = placeholder body, "signature only" (like `;` on a C# interface member). `pass` = "intentionally does nothing".
- New output = new class with `export()`; `run_export` doesn't change (open/closed).


## Night 13 — pandas intro

**Basics**
- DataFrame = a table (like `DataTable`), Series = one column.
- `df["name"]` gives a Series; `df[["name", "owner"]]` gives a DataFrame.
- Look first: `df.head()`, `df.shape` (rows, columns), `df.info()` (column types and missing values).

**Filtering (LINQ `Where`)**
- `df["environment"] == "PROD"` doesn't filter. It gives True/False per row (a mask).
- `df[mask]` keeps the full rows where the mask is True. `mask.sum()` counts them.
- Combine masks with `&`, `|`, `~`, not `and`, `or`, `not` ("truth value of a Series is ambiguous").
- Put brackets around each condition: `(df["type"] == "Flow") & (df["state"] == "Off")`.
- `.isin([...])` matches any value in a list; `.str.contains("...")` searches text.
- Filtering keeps the original row labels (8, 10...), it doesn't renumber from 0.

**`.loc[rows, columns]`**
- Filters rows and picks columns in one step: `df.loc[df["owner"].isna(), ["name", "environment"]]`.
- Use `.loc` to change values. `df[mask]["owner"] = ...` changes a temporary copy, not `df`.

**Missing values and dates**
- Blank CSV cells become `NaN`, not `""`. Use `.isna()` / `.notna()`.
- `parse_dates=["last_used"]` loads real dates; `(TODAY - df["last_used"]).dt.days` gives days unused.

**Excel**
- `read_excel` / `to_excel` need `openpyxl`. `index=False` leaves out the row labels.
- `>>>` is the Python prompt, `PS>` is PowerShell: start `python` before pasting Python code.
- Booleans are `True` / `False` (capitalised, unlike C#).

## Night 14 — groupby, merge, Excel export

**groupby (LINQ `GroupBy` / Power Query Group By)**
- `df.groupby("environment").size()` counts the rows in each group.
- groupby drops blank keys by default. Use `dropna=False` to keep them.
- `.size()` returns a Series; `.reset_index(name="count")` turns it into a DataFrame with normal columns.
- `as_index=False` also keeps the group name as a normal column.

**agg**
- Pattern: `new_column=("source_column", "calculation")`, e.g. `items=("name", "count")`.
- `"count"` skips blanks, `"size"` counts every row, `"nunique"` is a distinct count.

**merge (SQL JOIN / Power Query Merge)**
- `df.merge(owners, on="owner", how="left")` keeps every row on the left; no match gives `NaN`.
- The default is an inner join, which loses unmatched rows.
- Different key names: `left_on="owner", right_on="username"`, or rename the column first.
- `validate="m:1"` raises `MergeError` if the lookup table has duplicate keys.

**query**
- `full.query("status == 'Left'")` is the same as `full[full["status"] == "Left"]`.
- Inside the text you can use `and` / `or`, and `@` for a Python variable: `days_unused > @STALE_DAYS`.

**Excel export**
- `with pd.ExcelWriter(path) as writer:` plus `sheet_name=` writes several sheets to one file. `with` saves and closes it, like C# `using`.
- `mode="w"` (default) replaces the file; `mode="a"` adds to an existing one.
- `openpyxl` must be installed, but not imported.
- `PermissionError` usually means the workbook is open in Excel.

## Night 15: Week 3 recap
- Power Query → pandas: Filter Rows = mask, Group By = groupby + agg, Merge = merge, Close & Load = to_excel
- Two silent defaults: groupby drops blanks (`dropna=False`), merge is an inner join (`how="left"`)

## Night 16 — calling a local AI model
- `ollama` library: `Client(host=...).chat(model, messages, ...)`; the answer is in `response.message.content`
- system message = role and rules; user message = the question
- `think=False` skips Qwen3's reasoning; low `temperature` = more consistent answers
- Better prompts: give a role, the data and an exact output format
- The model can be wrong: check its claims against the data
- `load_dotenv()` + `os.getenv("NAME", "default")` reads settings; values are always strings
- `ConnectionError` = Ollama isn't running; `ResponseError` = e.g. model not found