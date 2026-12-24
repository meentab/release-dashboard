import json
import urllib.request


def summarize(decision: str, metrics: dict, failed: list[str]) -> str:
    prompt = (
        "Write a 3-sentence release summary for managers. "
        "Do not change the decision or invent facts.\n"
        f"Decision: {decision}\nMetrics: {metrics}\nFailed rules: {failed}"
    )
    body = json.dumps({"model": "llama3.2", "prompt": prompt, "stream": False}).encode()
    try:
        with urllib.request.urlopen("http://localhost:11434/api/generate", body, timeout=120) as r:
            return json.load(r)["response"]
    except OSError:
        return "AI summary is unavailable (Ollama is not running)."
