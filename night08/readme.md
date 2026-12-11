# Night 8: Running a local LLM on my laptop

No cloud service, no API key, and the data never leaves the machine.

## Setup
| | |
|---|---|
| Laptop | Intel Core Ultra 9 288V, Arc 140V iGPU, 32 GB RAM (shared with the GPU) |
| Runtime | [Ollama](https://ollama.com) 0.40.21 (Windows) |
| Model | `qwen3:8b` (about 5.6 GB) |

## Results: CPU vs GPU
Same prompt on both runs: *"Explain in 5 bullet points what a Power Platform DLP policy does and the most common mistake admins make with it."*

| | CPU | Arc 140V GPU |
|---|---|---|
| Generation speed | 8.04 tokens/s | **16.03 tokens/s** |
| Total time | 1m 44s | **31s** |
| Tokens generated | 834 | 481 |

The GPU roughly **doubles generation speed**. Part of the time difference also comes from the shorter answer on the second run.

## Getting the Arc iGPU to work
Out of the box, Ollama ran at **100% CPU**. Integrated GPUs are skipped by default. Two user environment variables fixed it:

```powershell
[Environment]::SetEnvironmentVariable("OLLAMA_VULKAN", "1", "User")
[Environment]::SetEnvironmentVariable("OLLAMA_IGPU_ENABLE", "1", "User")
```

Then **quit Ollama from the system tray** and open a new terminal. Ollama only reads these variables when it starts.

### Useful checks
- `ollama ps`: the PROCESSOR column shows `100% CPU` or `100% GPU`
- `ollama run qwen3:8b --verbose`: prints speed statistics after each answer
- `%LOCALAPPDATA%\Ollama\server.log`: search for `inference compute` to see which device Ollama picked
- If GPU output is garbled, set `OLLAMA_FLASH_ATTENTION=0` (not needed on my setup)

## Calling the model from Python
[`ask_local_ai.py`](ask_local_ai.py) sends a prompt to Ollama's local REST API (`http://localhost:11434/api/generate`) using only the standard library (`urllib` + `json`), the Python equivalent of `HttpClient` + `JsonSerializer`. Setting `"think": False` skips Qwen3's reasoning step for faster answers.

## Why this matters
Local models let me experiment with AI on governance and support data without sending anything to a cloud service. Coming up: AI summaries of governance reports and automatic triage of failing flows.