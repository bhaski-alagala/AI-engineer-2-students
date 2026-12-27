# AI Home Lab Control Center

A student-friendly FastAPI web application for recording home-lab servers and service links, viewing Proxmox LXC status, and (when explicitly configured) starting or shutting down LXC containers.

> **Important:** This is a learning project, not a hardened production control panel. It currently has no user login or role-based access control. Run it only on a trusted lab network. Do not expose it directly to the public internet.

## Features

- Server inventory: add, edit and delete server records.
- Dashboard: total, running, stopped and maintenance counts.
- Optional live Proxmox LXC status and IP lookup.
- Optional bulk start and reverse-order shutdown of registered LXC containers.
- Web Links page with DNS links and dynamically resolved container IP links.
- SQLite by default for a quick first run; PostgreSQL is supported through `DATABASE_URL`.
- Proxmox settings are kept in a local `.env` file and are not committed to Git.

## 1. Fork this repository

1. Sign in to GitHub.
2. Open <https://github.com/bhaski-alagala/AI-engineer-2-students>.
3. Click **Fork** near the top-right of the repository page.
4. Select your own GitHub account as the owner.
5. Keep the repository name `AI-engineer-2-students`, then click **Create fork**.

A fork is your own GitHub copy. You can experiment without changing the teacher's original repository.

## 2. Download (clone) your fork

Open a terminal on your computer. Replace `YOUR-GITHUB-USERNAME` with your GitHub username:

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/AI-engineer-2-students.git
cd AI-engineer-2-students
```

If Git is not installed, install Git first. You can also use GitHub's **Code → Download ZIP** option, extract the ZIP, and open the extracted folder in VS Code. Cloning with Git is recommended because it makes it easier to receive future updates.

## 3. Requirements

- Python 3.10 or newer
- Git (recommended)
- Internet access during the first package installation
- A Proxmox VE server and API token only if you want Proxmox integration

PostgreSQL is **not required** for the first run. The project uses a local SQLite database by default.

## 4. Install on Ubuntu / Debian

From the project directory:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
chmod +x scripts/setup_ubuntu.sh scripts/run.sh
./scripts/setup_ubuntu.sh
```

The setup script creates `.venv`, installs Python packages, and creates `.env` from `.env.example` if `.env` does not already exist.

## 5. Run the application

```bash
./scripts/run.sh
```

Open this address in your browser:

- On the same computer: <http://127.0.0.1:8080>
- From another computer on your LAN: `http://SERVER-IP:8080`

To stop the development server, press **Ctrl+C** in the terminal.

## 6. Install on Windows

Install Python 3.10+ and Git. Open PowerShell in the cloned project folder:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\setup_windows.ps1
```

Start the app:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8080
```

Open <http://127.0.0.1:8080>.

## 7. Configure Proxmox (optional)

The portal works without Proxmox. Without Proxmox credentials, you can still manage your server inventory and Web Links; live status and power controls remain unavailable.

1. In the project folder, open `.env` in a text editor.
2. Set the Proxmox host IP or DNS name, without `https://` or `:8006`.
3. Set the Proxmox node name exactly as shown in the Proxmox web interface.
4. Create a dedicated API token in Proxmox with only the permissions needed for your lab. Avoid using an unrestricted administrator token for student environments.
5. Enter the API user, token name and secret in `.env`.
6. If this portal itself runs in a Proxmox CT, set `PROXMOX_PORTAL_VMID` to that CT's VMID. Bulk start/shutdown will then skip the portal CT so it does not shut itself down.

Example `.env` values (replace every example with your own values):

```dotenv
PROXMOX_HOST=192.168.0.3
PROXMOX_NODE=pve
PROXMOX_USER=student-api@pve
PROXMOX_TOKEN_NAME=homelab-portal
PROXMOX_TOKEN_SECRET=PASTE_YOUR_TOKEN_SECRET_HERE
PROXMOX_VERIFY_SSL=false
PROXMOX_PORTAL_VMID=205
```

`PROXMOX_VERIFY_SSL=false` disables certificate verification and is intended only for a private lab using Proxmox's self-signed certificate. Use `true` when your machine trusts the Proxmox certificate.

**Never paste a real token into README.md, Python files, screenshots, classroom chat, or GitHub.** The `.env` file is ignored by Git. If a token is accidentally published, revoke it in Proxmox immediately and create a new one.

## 8. Optional PostgreSQL configuration

SQLite is the easiest way to start. To use PostgreSQL instead:

1. Install and start PostgreSQL.
2. Create a database and a dedicated database user.
3. Change `DATABASE_URL` in `.env` to a PostgreSQL SQLAlchemy URL:

```dotenv
DATABASE_URL=postgresql+psycopg2://homelab_user:URL_ENCODED_PASSWORD@127.0.0.1:5432/homelab
```

URL-encode special characters in the password. Restart the application after changing `.env`. The application creates its tables on startup; it does not migrate an existing database schema.

## 9. Add your lab servers

The database starts empty. Open the dashboard and select **Add Server**. Enter the Proxmox VMID/CTID, hostname, IP address, role and a starting status. For live Proxmox status, the VMID must refer to an LXC container on the configured node.

## 10. Common commands

| Task | Command |
|---|---|
| Start on Ubuntu | `./scripts/run.sh` |
| Stop | `Ctrl+C` |
| Check API health | `http://127.0.0.1:8080/health` |
| Install/update dependencies | `.venv/bin/pip install -r requirements.txt` |
| View API docs | `http://127.0.0.1:8080/docs` |

## 11. Keep your fork updated

Add the teacher's repository as the `upstream` remote once:

```bash
git remote add upstream https://github.com/bhaski-alagala/AI-engineer-2-students.git
```

Later, fetch and merge new teacher updates:

```bash
git fetch upstream
git switch main
git merge upstream/main
```

If you have made your own changes, commit them before merging. Resolve any merge conflicts in VS Code.

## Project structure

```text
AI-engineer-2-students/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── proxmox_api.py
├── deploy/
│   └── homelab-portal.service.example
├── scripts/
│   ├── run.sh
│   ├── setup_ubuntu.sh
│   └── setup_windows.ps1
├── static/
├── templates/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Learning checklist

- [ ] Fork the repository to your GitHub account.
- [ ] Clone your fork to your computer.
- [ ] Open the folder in VS Code.
- [ ] Run the setup script.
- [ ] Start the FastAPI application.
- [ ] Add at least two lab servers.
- [ ] Add one Web Link.
- [ ] (Optional) Configure Proxmox API access.
- [ ] Make a small code or documentation change, commit it, and push it to your fork.

## License

No open-source license is currently included. Use this repository for the classroom exercise; ask the repository owner before redistributing or reusing it outside that context.
