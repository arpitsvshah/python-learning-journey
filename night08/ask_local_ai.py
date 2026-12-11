# Night 8 - talk to the local model over HTTP, standard library only
import json
import urllib.request
from typing import TypedDict


class GenerateRequest(TypedDict):
    """Body sent to Ollama's /api/generate endpoint."""

    model: str
    prompt: str
    stream: bool
    think: bool


payload: GenerateRequest = {
    "model": "qwen3:8b",
    "prompt": "In one sentence: what is a playwright Software Testing tool?",
    "stream": False,
    "think": False,
}

request = urllib.request.Request(
    url="http://localhost:11434/api/generate",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read())

print(result["response"])
print(f"\n{result["eval_count"]} tokens in {result['eval_duration'] / 1e9:.1f}s")

