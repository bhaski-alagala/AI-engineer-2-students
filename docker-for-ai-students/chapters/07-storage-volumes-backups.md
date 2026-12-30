# Chapter 07 — Persistent Storage, Volumes, and Backups

**Week 3 · Saturday/Sunday**

## 7.1 The suitcase problem

A container has a writable layer. When the container is removed, that layer is removed too. If you save important files only inside that layer, you may lose them when you remove the container.

A Docker volume stores data outside the lifecycle of an individual container.

```mermaid
flowchart LR
  C[Container] -->|mount| V[(Docker volume)]
  V -->|data remains| C2[New replacement container]
  C -->|container removed| X[Writable layer removed]
  V -->|still exists| KEEP[(Volume data retained)]
```

## 7.2 Named volume lab

Create a volume:

```bash
docker volume create student-data
docker volume ls
docker volume inspect student-data
```

Write a file using a temporary container:

```bash
docker run --rm -v student-data:/data alpine:3.20 sh -c 'echo "My work survives the container" > /data/note.txt'
```

Read it from a different container:

```bash
docker run --rm -v student-data:/data alpine:3.20 cat /data/note.txt
```

The second container can read the same data because both mount the same named volume.

## 7.3 Bind mount lab

A bind mount shares a path from the Ubuntu host:

```bash
mkdir -p ~/docker-course/site
echo '<h1>Page from the host folder</h1>' > ~/docker-course/site/index.html
docker run -d --name bind-web -p 8087:80 -v "$HOME/docker-course/site:/usr/share/nginx/html:ro" nginx:alpine
```

Open `http://VM-IP:8087`. Edit the host's `index.html` and refresh the browser. The `:ro` suffix makes the mount read-only from the container.

```mermaid
flowchart LR
  HOST[Ubuntu folder: ~/docker-course/site] <-->|bind mount| WEB[Nginx container: /usr/share/nginx/html]
```

## 7.4 Volume versus bind mount

| Named volume | Bind mount |
|---|---|
| Managed by Docker | Points to a specific host path |
| Good for databases and application data | Good for source code and explicit host file sharing |
| Easier to move between container definitions | Depends on host directory layout and permissions |

## 7.5 Persistent database example with Compose

This example uses PostgreSQL. Use a disposable lab password only. Never commit real passwords into GitHub.

```yaml
services:
  database:
    image: postgres:16
    environment:
      POSTGRES_DB: classroom
      POSTGRES_USER: student
      POSTGRES_PASSWORD: change-this-lab-password
    volumes:
      - database-data:/var/lib/postgresql/data
volumes:
  database-data:
```

The password is intentionally a placeholder. For shared or production environments, use an uncommitted environment file or a secrets manager and follow the image's security guidance.

## 7.6 Backup a named volume

For a small disposable teaching volume:

```bash
docker run --rm -v student-data:/source:ro -v "$PWD:/backup" alpine:3.20 tar czf /backup/student-data-backup.tgz -C /source .
```

Inspect the archive:

```tar -tzf student-data-backup.tgz```

Restore testing should be done into a new volume, not over the only copy of important data.

```bash
docker volume create student-data-restore
docker run --rm -v student-data-restore:/target -v "$PWD:/backup:ro" alpine:3.20 sh -c 'tar xzf /backup/student-data-backup.tgz -C /target'
docker run --rm -v student-data-restore:/data alpine:3.20 cat /data/note.txt
```

For live databases, use a database-consistent backup method such as the database's dump tool or a coordinated backup procedure. Copying a live database's files is not always a consistent backup.

## 7.7 Important safety

- `docker compose down` normally removes Compose containers and networks but keeps named volumes.
- `docker compose down --volumes` removes declared named volumes and can destroy database data.
- `docker volume prune` removes unused volumes. Do not run it unless the consequences are understood.
- A Proxmox snapshot is not a substitute for a verified backup.
- Keep backups separate from the same disk that stores the original data.

## 7.8 Review

1. What happens to a container writable layer when the container is removed?
2. Which mount type is managed by Docker?
3. When is a bind mount useful?
4. Why is a live database file copy not always a safe backup?
5. Demonstrate a restore into a new volume.
