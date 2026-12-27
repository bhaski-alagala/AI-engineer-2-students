# Docker Practical Lab — Deploy the HomeLab Portal

**Audience:** Beginner Docker students  
**Application:** FastAPI HomeLab Portal  
**Outcome:** Students install Docker, build an image, run a container, publish a port, persist data with a volume, inspect logs and deploy with Docker Compose.

## Learning objectives

By the end of this lab, students should be able to explain:

- Image vs container.
- Dockerfile instructions: `FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV`, `EXPOSE`, `CMD`.
- Port publishing: host port 8080 to container port 8080.
- Environment variables and why secrets must not be baked into images.
- Bind mounts vs named volumes.
- Container lifecycle, logs, health checks and restart policies.
- Why an application container should run as a non-root user.

## Lab topology

```text
Student browser
    |
    | http://CT-IP:8080
    v
Ubuntu Docker CT :8080
    |
    | published port
    v
homelab-portal container :8080
    |
    +---- /data/homelab.db
          named Docker volume
```

## Part 1 — Prepare the Ubuntu CT

Before installing Docker, create and configure a dedicated Proxmox LXC container.

Follow the complete [Proxmox CT preparation guide](./PROXMOX-CT-DOCKER-SETUP.md).

The recommended lab CT has:

- Ubuntu Server 24.04 LTS
- Unprivileged LXC
- 2 CPU cores
- 4 GB RAM
- 2 GB swap
- 20 GB root disk
- Static LAN IP
- Nesting and Keyctl enabled

## Part 2 — Install Docker Engine and Compose

Follow the complete internal [Docker Engine and Compose installation guide](./DOCKER-INSTALL-UBUNTU.md).

Verify before continuing:

```bash
sudo systemctl is-active docker
sudo docker --version
sudo docker compose version
sudo docker run hello-world
```

Do not continue until the test container runs successfully.

## Part 3 — Get the student project

Students should fork the teacher repository on GitHub, then clone their own fork:

```bash
git clone https://github.com/YOUR-USERNAME/AI-engineer-2-students.git
cd AI-engineer-2-students/homelab-portal
```

Create the local environment file:

```bash
cp .env.example .env
```

Do not commit `.env`. It may contain private credentials.

## Part 4 — Build the image

```bash
docker build -t homelab-portal:1.0 .
docker image ls
docker image inspect homelab-portal:1.0
```

Discuss the build context, image layers, cache and why `.dockerignore` excludes local virtual environments and secrets.

## Part 5 — Run a container manually

```bash
docker run -d \
  --name homelab-portal-lab \
  -p 8080:8080 \
  -e DATABASE_URL=sqlite:////data/homelab.db \
  -e ENABLE_PROXMOX_POWER_ACTIONS=false \
  -v homelab_portal_lab_data:/data \
  --restart unless-stopped \
  homelab-portal:1.0
```

Open `http://CT-IP:8080` from a computer that can reach the CT.

Explain:

- `-d`: detached mode.
- `--name`: friendly container name.
- `-p`: host-to-container port mapping.
- `-e`: environment variable.
- `-v`: named volume for persistent database storage.
- `--restart`: restart policy.

## Part 6 — Inspect and manage the container

```bash
docker ps
docker ps -a
docker logs homelab-portal-lab
docker logs -f homelab-portal-lab
docker inspect homelab-portal-lab
docker stats homelab-portal-lab
docker exec -it homelab-portal-lab sh
```

Inside the container, try:

```sh
whoami
pwd
ls -la
```

The application should run as a non-root user.

## Part 7 — Prove volume persistence

Add a sample server record in the portal. Then remove the container:

```bash
docker stop homelab-portal-lab
docker rm homelab-portal-lab
```

Run the same `docker run` command again with the same volume name. The server records should still exist.

Explain that removing a container does not remove a named volume.

## Part 8 — Use Docker Compose

Stop and remove the manually created container first:

```bash
docker rm -f homelab-portal-lab
```

Start the Compose project:

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f
```

Useful commands:

```bash
docker compose stop
docker compose start
docker compose restart
docker compose down
docker compose up -d
```

**Important:** `docker compose down -v` deletes the named database volume. Do not use it if students need to retain their records.

## Part 9 — Student exercises

1. Change the host port from 8080 to 8090. Which side of the port mapping changed?
2. Add a custom container name and explain why names are useful.
3. Stop and start the container. Does the database remain?
4. Remove the container and recreate it with the same named volume. Are the records still there?
5. Run `docker inspect` and identify the volume mount and published port.
6. View the health status with `docker ps`.
7. Build a second image tag, such as `homelab-portal:1.1`.
8. Change the restart policy and explain the difference.
9. Explain why API tokens belong in environment configuration, not in the Dockerfile.
10. Explain the difference between a Docker image, a running container and a volume.

## Part 10 — Optional advanced exercise: PostgreSQL

The default Compose lab uses SQLite so that the first deployment is simple. As an advanced exercise, add a PostgreSQL service to Compose, create a persistent database volume and configure the portal's `DATABASE_URL` to use the PostgreSQL service name as its hostname.

Students should learn service-name DNS on a Compose network, database credentials, readiness/health checks and persistent database storage. Do not expose PostgreSQL's port to the LAN unless the exercise specifically requires it.

## Cleanup

```bash
docker compose down
```

This removes the Compose containers and network but keeps the named volume. To deliberately delete the database volume after confirming that the data is disposable:

```bash
docker compose down -v
```

## Instructor notes

Suggested flow for a 2–3 hour practical:

1. 20 min — CT preparation and Docker concepts.
2. 25 min — Docker installation and verification.
3. 25 min — Dockerfile walkthrough and image build.
4. 25 min — Run, publish ports and test the app.
5. 20 min — Logs, exec, inspect, stats and health.
6. 20 min — Named volume and persistence experiment.
7. 25 min — Docker Compose and student exercises.

Ask students to explain each command before running it. The goal is to understand the container lifecycle, not just copy commands.
