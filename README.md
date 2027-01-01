# 🐍 Python Learning Journey: a Power Platform Dev Learns Python

I'm a Power Platform / SharePoint / .NET developer learning Python **in public**:
1 hour a night, 12 weeks, alongside a full-time job.

**Goal:** use Python + local AI to automate Power Platform governance, development and support.

## ⭐ Highlights so far
- **Local AI, fully offline** ([night08](night08/)): Qwen3 8B running on my laptop with Ollama, called from Python over localhost. Enabling the Arc 140V integrated GPU doubled the speed: **8 → 16 tokens/s**.
- **Inventory report** ([night09](night09/)): reads an app and flow export and flags stale, turned-off and orphaned resources.
- **Excel governance report** ([night14](night14/)): joins the inventory to owner details and exports a workbook with summary, inventory, cleanup and leavers sheets.

## 🗺️ Roadmap
| Weeks | Focus | Status |
|---|---|---|
| 1–2 | Python fundamentals, functions, files, first local AI | ✅ Done |
| 3 | Tooling (venv, pip), classes, pandas | ✅ Done |
| 4 | Governance report + local AI summary | ⏳ In progress |
| 5–7 | Dataverse & Graph APIs, AI failed-flow analyser | |
| 8–9 | FastAPI + Power Apps custom connector | |
| 10–12 | RAG policy bot + AI agent (running locally) | |

## ✅ Progress
| Night | Topic | Code / post |
|---|---|---|
| 1 | Setup, first script | [night01](night01/) |
| 2 | Variables, strings, input | [night02](night02/) |
| 3 | Lists, dicts, tuples, sets | [night03](night03/) |
| 4 | Loops & comprehensions (Python's LINQ) | [night04](night04/) |
| 5 | 📣 Week 1 write-up | [Blog: Learning Python as a Power Platform developer](https://arpitshah.me/learning-python-power-platform-developer/) |
| 6 | Functions, type hints, default & keyword arguments | [night06](night06/) |
| 7 | Exceptions, CSV files, TypedDict | [night07](night07/) |
| 8 | 🤖 Local LLM with Ollama: CPU vs GPU benchmark | [night08](night08/) |
| 9 | Inventory report: stale, turned-off and orphaned resources | [night09](night09/) |
| 10 | 📣 Week 2 write-up | [Blog: C# vs Python, 5 things that caught me out](https://arpitshah.me/c-vs-python-5-things-that-caught-me-out/) |
| 11 | .venv, pip, requirements.txt, modules & packages | [night11](night11/) |
| 12 | Classes, @dataclass, duck typing (Protocol) | [night12](night12/) |
| 13 | pandas intro: read CSV/Excel, select, filter, missing values | [night13](night13/) |
| 14 | pandas groupby, merge, multi-sheet Excel report | [night14](night14/) |
| 15 | 📣 Week 3 write-up | [Blog: pandas is Power Query for developers](https://arpitshah.me/pandas-power-query-for-developers/) |
| 16 | 🤖 Calling a local AI model from Python, settings in `.env` | [night16](night16/) |

## 💡 C# → Python notes
Nightly notes on what's different coming from C#: [notes.md](notes.md)

## 🛠️ Stack
Python 3.15 · pandas · VS Code · Git/GitHub · Ollama (Qwen3 8B, local) · coming next: FastAPI

## 🤝 Connect
[LinkedIn](https://www.linkedin.com/in/arpitsshah) · [Blog](https://arpitshah.me)