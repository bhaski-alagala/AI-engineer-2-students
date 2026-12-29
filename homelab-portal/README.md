# HomeLab Portal — Student Lab

A practical home-lab dashboard and deployment project. Students learn FastAPI, Python, SQLite, optional PostgreSQL, Proxmox API integration, Linux services, Docker images, containers, volumes and Docker Compose using one application.

> **Safety:** This is a classroom project, not a hardened production control panel. It has no user authentication or role-based access control. Run it only on a trusted private lab network. Do not expose it directly to the internet. Proxmox power controls are disabled by default.

## Features

- Add, edit and delete server inventory entries.
- Dashboard summary for total, running, stopped and maintenance servers.
- Add, edit and delete web links.
- Optional live Proxmox LXC status and IP lookup.
- Optional bulk start and reverse-order shutdown of registered LXC containers.
- SQLite by default; no database server is needed for the first run.
- PostgreSQL is available as an advanced exercise.
- Dockerfile and Docker Compose deployment.
- Persistent database volume in Docker.
- Optional systemd installation for automatic startup on Linux.
- Student-safe Proxmox power-control gate, disabled by default.

## Complete instructor setup record

For the full step-by-step guide covering Proxmox LXC creation, Ubuntu preparation, Docker installation, deployment, API token permissions, troubleshooting and the verified screenshots, see **[docs/full.md](./docs/full.md)**.

## 1. Fork the teacher's repository

1. Sign in to GitHub.
2. Open <https://github.com/bhaski-alagala/AI-engineer-2-students>.
3. Click **Fork**.
4. Select your GitHub account and click **Create fork**.

Changes in your fork do not change the teacher's original repository.

## 2. Clone your fork

Replace `YOUR-GITHUB-USERNAME` with your GitHub username:

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/AI-engineer-2-students.git
cd AI-engineer-2-students/homelab-portal
```

You can also use GitHub's **Code → Download ZIP** option. Git clone is recommended because it makes future updates easier.

## 3. Choose how to run the project

There are three ways to run the same FastAPI application:

| Method | Best for learning |
|---|---|
| Python virtual environment | Python, FastAPI and Uvicorn fundamentals |
| Docker Compose | Dockerfile, images, containers, ports, volumes and environment |
| systemd | Linux services and automatic startup after reboot |

**Recommended for the Docker class:** use Docker Compose. Students do not need to install Python packages on the host; Docker builds the application image.

## 4. Option A — Run directly with Python (Ubuntu / Debian)

Requirements: Python 3.10+, Git and internet access for package installation. PostgreSQL is not required.

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
chmod +x scripts/*.sh
./scripts/setup_ubuntu.sh
./scripts/run.sh
```

Open:

- Same computer: <http://127.0.0.1:8080>
- Another computer on your LAN: `http://SERVER-IP:8080`
- API documentation: <http://127.0.0.1:8080/docs>
- Health check: <http://127.0.0.1:8080/health>

Press **Ctrl+C** to stop the development server.

## 5. Option B — Run with Docker Compose (recommended for Docker training)

Requirements: Docker Engine and the Docker Compose plugin. Follow the self-contained [Ubuntu Docker installation guide](./docs/DOCKER-INSTALL-UBUNTU.md). For Proxmox LXC, first complete the [CT preparation guide](./docs/PROXMOX-CT-DOCKER-SETUP.md).

From inside `homelab-portal`:

```bash
cp .env.example .env
docker compose up -d --build
```

Open <http://localhost:8080> or `http://SERVER-IP:8080` from another computer on your LAN.

Useful commands:

```bash
docker compose ps
docker compose logs -f
docker compose exec homelab-portal sh
docker compose restart
docker compose stop
docker compose start
docker compose down
```

The database is stored in the named volume `homelab_portal_data`, so it survives container replacement and ordinary `docker compose down`.

**Warning:** `docker compose down -v` deletes the database volume and its records. Use it only when you intentionally want to erase the lab data.

The app container runs as a non-root user. The host port is 8080 and the container port is 8080. Students can change the host side of the port mapping in `docker-compose.yml`, for example `8090:8080`.

### Docker practical lesson

Follow the complete instructor/student exercise: [Docker Practical Lab](./docs/DOCKER-LAB.md).

It covers image builds, manual `docker run`, port mapping, environment variables, named volumes, health checks, logs, inspection, Compose and cleanup.

## 6. Option C — Automatic startup with systemd (Ubuntu / Debian)

Use this when running directly on Linux and you want the portal to start automatically after a reboot.

From inside the project directory:

```bash
chmod +x scripts/*.sh
sudo ./scripts/install_systemd.sh
```

The installer copies the project to `/opt/homelab-portal`, creates a restricted service account, installs Python dependencies, stores SQLite data under `/var/lib/homelab-portal`, and enables the systemd service.

Useful commands:

```bash
sudo systemctl status homelab-portal
sudo systemctl restart homelab-portal
sudo systemctl stop homelab-portal
sudo journalctl -u homelab-portal -f
```

Open `http://SERVER-IP:8080`. The service listens on port 8080 on all interfaces. Allow that port through the host firewall only on the trusted lab network.

To update the installed app after downloading new code, copy the updated project to `/opt/homelab-portal`, reinstall requirements if they changed, then restart the service. Review local configuration before overwriting `.env`.

## 7. Windows setup (Python option)

Install Python 3.10+ and Git. Open PowerShell in the `homelab-portal` directory:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\setup_windows.ps1
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8080
```

Open <http://127.0.0.1:8080>. Docker Desktop can also be used with the same Compose instructions.

## 8. Student-safe mode and optional Proxmox integration

The project runs without Proxmox. Without Proxmox credentials, students can manage inventory and web links locally.

To enable read-only Proxmox status/IP integration, set the following in the local `.env` file:

```dotenv
PROXMOX_HOST=YOUR_PROXMOX_IP
PROXMOX_NODE=YOUR_NODE_NAME
PROXMOX_USER=YOUR_API_USER
PROXMOX_TOKEN_NAME=YOUR_TOKEN_NAME
PROXMOX_TOKEN_SECRET=YOUR_PRIVATE_TOKEN_SECRET
PROXMOX_VERIFY_SSL=true
PROXMOX_PORTAL_VMID=
ENABLE_PROXMOX_POWER_ACTIONS=false
```

For a private lab using Proxmox's default self-signed certificate, you may need `PROXMOX_VERIFY_SSL=false`. Prefer installing/trusting a valid certificate where possible.

Power operations remain disabled unless an administrator explicitly changes:

```dotenv
ENABLE_PROXMOX_POWER_ACTIONS=true
```

Restart the application/container after changing the configuration. Keep the feature disabled on shared student installations unless students are intentionally working in an isolated Proxmox lab with a restricted API token.

**Never commit or share a real Proxmox token.** The `.env` file is excluded from Git and Docker build context. If a token is exposed, revoke it in Proxmox immediately and create a replacement. Use a dedicated API identity with least-privilege permissions; do not use a personal root token for student exercises.

## 9. Optional advanced topic — PostgreSQL

SQLite is the default. For an advanced PostgreSQL exercise, install PostgreSQL, create a database and dedicated user, then set a URL-encoded connection string in `.env`:

```dotenv
DATABASE_URL=postgresql+psycopg2://homelab_user:URL_ENCODED_PASSWORD@127.0.0.1:5432/homelab
```

For Docker Compose, `127.0.0.1` refers to the app container itself, not a separate PostgreSQL container. If PostgreSQL is another Compose service, use its Compose service name as the database hostname. Configure persistent storage and readiness checks for the database.

Tables are created automatically at application startup. This beginner project does not yet include database migration tooling.

## 10. Student practice checklist

- [ ] Fork the repository and clone your fork.
- [ ] Run the application with Python.
- [ ] Add two server records and one web link.
- [ ] Explore the FastAPI documentation at `/docs`.
- [ ] Build the Docker image.
- [ ] Run a container and publish port 8080.
- [ ] Inspect logs, health status and container configuration.
- [ ] Prove that a named volume preserves the database after container replacement.
- [ ] Run the project with Docker Compose.
- [ ] Explain the difference between image, container, port mapping and volume.
- [ ] (Optional) Install the systemd service and verify startup after reboot.
- [ ] (Optional) Configure read-only Proxmox integration.

## Project layout

```text
homelab-portal/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── proxmox_api.py
├── deploy/
│   └── homelab-portal.service.example
├── docs/
│   └── DOCKER-LAB.md
├── scripts/
│   ├── install_systemd.sh
│   ├── run.sh
│   ├── setup_ubuntu.sh
│   └── setup_windows.ps1
├── static/
├── templates/
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## Security and classroom use

This project is designed for learning on a trusted private network, not direct internet exposure. It currently has no login/authentication or CSRF protection. The student-safe Proxmox power-action gate is a guardrail, not a substitute for authentication, network isolation and least-privilege Proxmox permissions.

## License

No open-source license has been added yet. Ask the repository owner before redistributing or reusing the project outside the class.
