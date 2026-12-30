# Chapter 10 — AI Application Stack and Capstone

**Week 4 · Saturday/Sunday**

## 10.1 The capstone goal

Build a small AI-ready local application stack. Students should demonstrate container operations, networking, Compose, logs, and persistent data. The capstone can run with CPU-only components; connecting a large model is optional.

## 10.2 Architecture

```mermaid
flowchart TB
  B[Student browser] -->|published port| UI[Web interface / demo]
  UI --> API[Python API]
  API --> O[Ollama model service]
  API --> V[(Vector data service - optional)]
  API --> DB[(PostgreSQL - optional)]
  O --> M[(Persistent model volume)]
  DB --> D[(Persistent database volume)]
  subgraph COMPOSE["Docker Compose project"]
    UI
    API
    O
    V
    DB
  end
```

## 10.3 Minimum capstone requirements

Every student must:
1. Create a project folder with `compose.yaml`.
2. Run at least two services on a Compose network.
3. Publish only the necessary web-facing port.
4. Use a named volume for persistent data.
5. Display service status and logs.
6. Stop and recreate a container and demonstrate that volume data survives.
7. Write a short troubleshooting record.
8. Document how to start and stop the project.
9. Keep secrets out of GitHub.

## 10.4 Starter Compose exercise

This safe starter runs a web server and a small Redis service. It is a demonstration of service orchestration; the Nginx service does not call Redis.

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "127.0.0.1:8091:80"
    networks:
      - app-net
    restart: unless-stopped
  cache:
    image: redis:7-alpine
    networks:
      - app-net
    volumes:
      - redis-data:/data
    command: ["redis-server", "--appendonly", "yes"]
    restart: unless-stopped

networks:
  app-net:
    driver: bridge

volumes:
  redis-data:
```

Run and inspect:

```bash
docker compose config
docker compose up -d
docker compose ps
docker compose logs
docker compose exec cache redis-cli ping
```

Expected result from Redis: `PONG`.

Check persistence:

```bash
docker compose exec cache redis-cli SET course "Docker for AI students"
docker compose down
docker compose up -d
docker compose exec cache redis-cli GET course
```

Expected: the stored value remains because the named volume is retained. Do not add `--volumes` to the `down` command for this exercise.

## 10.5 Optional Ollama integration

Once the Compose basics work, add the Ollama service from Chapter 09. Keep it CPU-only for the baseline lab. Download a small model only after checking RAM and free disk. The capstone can pass without a large model download if hardware is limited.

## 10.6 Student presentation

Each student presents:
- A diagram of the system.
- A short explanation of each service.
- The Compose file.
- The command used to start the stack.
- A screenshot of `docker compose ps`.
- A log excerpt (remove secrets and personal data).
- A data persistence test.
- One problem encountered and how it was diagnosed.

## 10.7 Assessment rubric

| Area | Marks |
|---|---:|
| Correct explanation of Docker concepts | 15 |
| VM and Docker setup evidence | 10 |
| Images and container lifecycle | 15 |
| Network and port understanding | 10 |
| Compose stack works | 15 |
| Persistent data and restore test | 15 |
| Logs and troubleshooting | 10 |
| Safe configuration and presentation | 10 |
| **Total** | **100** |

## 10.8 Instructor acceptance test

Before teaching, the instructor should run every command from a clean VM snapshot, confirm expected output, verify browser access from a student machine, test the data persistence sequence, and note any model download size or performance issues. Do not mark optional GPU work as required for all students.
