# Chapter 09 — Docker in the AI World

**Week 4 · Saturday**

## 9.1 Why AI teams use containers

An AI application is rarely just one model file. It may need Python, machine-learning libraries, a model server, an API, a vector database, a user interface, and monitoring. Containers help package services so developers can reproduce the same software environment on another machine.

```mermaid
flowchart TB
  U[User] --> UI[Chat / web UI]
  UI --> API[Python API]
  API --> MODEL[Model server]
  API --> VDB[(Vector database)]
  API --> DB[(Application database)]
  MODEL --> WEIGHTS[(Model weights volume)]
```

Docker is useful for:
- Reproducible Python and ML environments.
- Running model-serving tools such as Ollama or vLLM.
- Running Jupyter notebooks for experiments.
- Running APIs separately from model servers.
- Starting databases, caches, vector search, and monitoring services.
- Testing a complete AI application stack locally or in CI.

Containers do not make a model magically smaller or faster. Model memory, CPU/GPU capability, storage, and software compatibility still matter.

## 9.2 AI lab stages

| Stage | Lab | Hardware |
|---|---|---|
| Beginner | Python API container | CPU |
| Beginner | Ollama container with a small model | CPU; allow enough RAM and disk |
| Intermediate | API + model service + database using Compose | CPU |
| Advanced | GPU-enabled inference container | Compatible GPU, host driver, passthrough, container toolkit |
| Advanced | vLLM OpenAI-compatible model server | Usually a suitable GPU and significant VRAM |

Do CPU-first labs before attempting GPU passthrough.

## 9.3 Example A — Python AI-ready API container

This small service is a teaching API skeleton. It does not run a neural network yet.

Create files:

```bash
mkdir -p ~/docker-course/ai-api
cd ~/docker-course/ai-api
```

Create `app.py`:

```python
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({
            "message": "Hello from an AI application container",
            "next_step": "Connect a model service"
        }).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
```

Create `Dockerfile`:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app.py .
EXPOSE 8000
CMD ["python", "app.py"]
```

Build and run:

```bash
docker build -t student-ai-api:1.0 .
docker run -d --name student-ai-api -p 8090:8000 student-ai-api:1.0
curl http://localhost:8090
docker logs student-ai-api
```

## 9.4 Example B — Ollama CPU-only container

Ollama publishes an official Docker image. This example uses a Docker volume so model data does not live only in the container writable layer.

```bash
docker volume create ollama-data
docker run -d --name ollama   -p 11434:11434   -v ollama-data:/root/.ollama   ollama/ollama
```

Check the service:

```bash
docker ps
docker logs --tail 50 ollama
curl http://localhost:11434/api/tags
```

Run a small model interactively inside the container (model names and requirements can change; choose a small current model appropriate for available RAM and disk):

```bash
docker exec -it ollama ollama run gemma3:1b
```

Model weights can be several gigabytes. Check free storage before downloading. CPU inference may be slow, and the 8 GiB VM may need a smaller quantized model or more RAM. This is a demonstration, not a production performance target.

```mermaid
flowchart LR
  APP[Student app] -->|HTTP API :11434| O[Ollama container]
  O -->|loads| M[(ollama-data volume: model files)]
  O --> CPU[VM CPU and RAM]
```

Ollama API endpoint is available at the VM on port 11434 if published to the LAN. For classroom safety, bind to loopback or restrict access with firewall rules unless remote students genuinely need it.

## 9.5 Example C — Compose for Ollama

Create a folder and `compose.yaml`:

```yaml
services:
  ollama:
    image: ollama/ollama
    ports:
      - "127.0.0.1:11434:11434"
    volumes:
      - ollama-data:/root/.ollama
    restart: unless-stopped
volumes:
  ollama-data:
```

Start:

```bash
docker compose up -d
docker compose ps
docker compose logs -f ollama
```

Use a second terminal:

```bash
docker exec -it "$(docker compose ps -q ollama)" ollama run gemma3:1b
```

## 9.6 Example D — vLLM and GPU inference (advanced / optional)

vLLM provides official Docker deployment instructions and an OpenAI-compatible server. A typical NVIDIA example resembles:

```bash
docker run --rm --gpus all \
  -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \
  -p 8000:8000 \
  --ipc=host \
  vllm/vllm-openai:latest \
  --model Qwen/Qwen3-0.6B
```

This requires a compatible NVIDIA GPU, working host driver, GPU access in the VM, NVIDIA Container Toolkit configured for Docker, sufficient VRAM, and model access where applicable. The command is a conceptual lab starting point; check the current vLLM documentation and model requirements before running. Do not assume an ordinary Proxmox VM automatically sees the host GPU.

## 9.7 What is a vector database?

AI retrieval systems can store embeddings (numeric representations of text or other data) and search for similar items. A vector database is one component in a retrieval-augmented generation (RAG) system.

```mermaid
flowchart LR
  DOC[Documents] --> EMB[Embedding model]
  EMB --> V[(Vector database)]
  Q[User question] --> QE[Question embedding]
  QE --> SEARCH[Similarity search]
  V --> SEARCH
  SEARCH --> CTX[Relevant context]
  CTX --> LLM[Language model]
  LLM --> ANSWER[Answer]
```

Docker can run a vector database as a separate service next to the API and model server. Students should learn the data lifecycle and backups before storing real documents.

## 9.8 AI container safety

- Never put model provider API keys in a Dockerfile or Git repository.
- Use environment variables or secrets mechanisms appropriately; remember environment variables may be visible to privileged host administrators.
- Do not publish model APIs or vector databases to the internet by default.
- Pull images from trusted publishers and pin versions for reproducible work.
- Keep model weights and vector data in persistent volumes and back them up.
- Check model licenses, dataset permissions, and privacy obligations.
- GPU use needs a compatible driver/toolkit stack; Docker alone does not provide GPU drivers.

## 9.9 Review

1. Why might an AI system use several containers?
2. What does the Ollama volume preserve?
3. What is the difference between a model server and a Python API?
4. What additional components are needed for NVIDIA GPU access?
5. What problem does a vector database help solve?
