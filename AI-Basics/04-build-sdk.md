# 📦 Chapter 4: Build your own SDK

> **New words:** **API** = Application Programming Interface · **SDK** = Software Development Kit

**API** = the restaurant's order window. **SDK** = a friendly waiter who uses the window for you.

```mermaid
flowchart LR
  Y[🧒 Your app] --> S[📦 Your SDK] --> A[🚪 API] --> M[🧠 Model]
```

## Step 1: Make folders
```bash
mkdir -p tinyai-sdk/tinyai && cd tinyai-sdk
python3 -m venv .venv && source .venv/bin/activate
```
## Step 2: Write `tinyai/__init__.py`
It works with any OpenAI-compatible API, such as the one from the [FreeLLM lab](../FreeLLM-API-Home-Lab-Setup/).
```python
import json, os, urllib.request

class TinyAI:
    def __init__(self):
        self.url = os.environ["LLM_BASE_URL"].rstrip("/")   # usually ends in /v1
        self.key = os.environ["LLM_API_KEY"]
        self.model = os.environ["LLM_MODEL"]

    def chat(self, messages):
        body = json.dumps({"model": self.model, "messages": messages}).encode()
        req = urllib.request.Request(self.url + "/chat/completions", body, {
            "Authorization": "Bearer " + self.key,
            "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)["choices"][0]["message"]["content"]

    def ask(self, question):
        return self.chat([{"role": "user", "content": question}])
```
## Step 3: Write `pyproject.toml`
```toml
[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"
[project]
name = "tinyai"
version = "0.1.0"
```
## Step 4: Install and use
```bash
pip install -e .
export LLM_BASE_URL="http://YOUR-SERVER:PORT/v1" LLM_MODEL="YOUR-MODEL"
read -rs LLM_API_KEY && export LLM_API_KEY
python -c 'from tinyai import TinyAI; print(TinyAI().ask("What is AI?"))'
```
## Step 5: Grow it
✅ Friendly errors ✅ Retries ✅ Tests with a fake server ✅ README ✅ Version numbers

---
<p align="center"><sub>Prepared by Bhaskar</sub></p>
