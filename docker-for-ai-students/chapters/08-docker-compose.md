# Chapter 08 — Docker Compose

**Week 3 · Sunday**

## 8.1 Why Compose?

Imagine setting up a school science fair. You need a table, power, labels, and a working experiment. You could arrange each item one by one every time, or you could keep a plan.

Docker Compose uses a YAML file (commonly `compose.yaml`) to describe an application made of services, networks, and volumes. A single Compose command can create and manage the application stack.

## 8.2 One application, several services

```mermaid
flowchart TB
  B[Browser] --> WEB[Web service]
  WEB --> API[API service]
  API --> DB[(Database service)]
  subgraph COMPOSE["One Compose application"]
    WEB
    API
    DB
    NET[Private network]
    VOL[(Persistent volume)]
  end
  API --> NET
  DB --> VOL
```

## 8.3 First Compose application

```bash
mkdir -p ~/docker-course/compose-web
cd ~/docker-course/compose-web
```

Create `compose.yaml`:

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8088:80"
    restart: unless-stopped
```

Validate and start:

```bash
docker compose config
docker compose up -d
docker compose ps
docker compose logs
```

Visit `http://VM-IP:8088`.

Stop without deleting the container:

```bash
docker compose stop
docker compose start
```

Stop and remove the stack:

```bash
docker compose down
```

## 8.4 Compose with a bind-mounted page

Create `site/index.html`, then use:

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8088:80"
    volumes:
      - ./site:/usr/share/nginx/html:ro
    restart: unless-stopped
```

Compose resolves the relative path from the project directory.

## 8.5 A three-service teaching stack

This example shows an API, Redis cache, and PostgreSQL database. It is a learning skeleton, not a complete production architecture. A real API image and application configuration must be supplied by the instructor before execution.

```yaml
services:
  api:
    image: nginx:alpine
    ports:
      - "8089:80"
    depends_on:
      - cache
      - database
  cache:
    image: redis:7-alpine
  database:
    image: postgres:16
    environment:
      POSTGRES_DB: classroom
      POSTGRES_USER: student
      POSTGRES_PASSWORD: use-a-lab-only-password
    volumes:
      - pg-data:/var/lib/postgresql/data
volumes:
  pg-data:
```

The Nginx container in this demonstration does not actually query Redis or PostgreSQL; the stack is used to see multiple services, service DNS names, and a persistent volume. Students should not mistake `depends_on` for full application readiness or a database health guarantee.

## 8.6 Most-used Compose commands

```bash
docker compose config
docker compose pull
docker compose build
docker compose up -d
docker compose ps
docker compose logs -f
docker compose exec web sh
docker compose restart
docker compose stop
docker compose start
docker compose down
```

To remove named volumes as well:

```bash
docker compose down --volumes
```

**Warning:** this can delete database data. Do not run during a data-persistence exercise.

## 8.7 Compose project lifecycle

```mermaid
flowchart TD
  YAML[compose.yaml] --> CFG[docker compose config]
  CFG --> UP[docker compose up -d]
  UP --> RUN[Services + network + volumes]
  RUN --> LOGS[docker compose logs]
  RUN --> UPDATE[Edit config / image]
  UPDATE --> UP
  RUN --> DOWN[docker compose down]
```

## 8.8 Student challenge

Build a Compose project with an Nginx web server and a named volume. Use a custom bridge network. Confirm the service status, inspect logs, stop and start the project, then prove the data remains.

## 8.9 Review

1. What problem does Compose solve?
2. What is a service in a Compose file?
3. Why do we run `docker compose config`?
4. What does `docker compose down` do?
5. Why is `down --volumes` potentially dangerous?
