# HomeLab Portal — Student Lab

A beginner-friendly FastAPI dashboard for managing a home-lab server inventory and service links. It can optionally connect to Proxmox VE to read LXC status/IP addresses and start or shut down registered containers.

> **Safety:** This is a classroom project, not a hardened production control panel. It has no user authentication or role-based access control. Run it only on a trusted private lab network. Do not expose it directly to the internet. Proxmox power controls are disabled until you configure an API token.

## Features

- Add, edit and delete server inventory entries.
- Dashboard summary for total, running, stopped and maintenance servers.
- Add, edit and delete web links.
- Optional live Proxmox LXC status and IP lookup.
- Optional bulk start and reverse-order shutdown of registered LXC containers.
- SQLite database by default, so students can run it without installing PostgreSQL.
- PostgreSQL is supported by changing `DATABASE_URL` in `.env`.
- Local secrets are stored in `.env`, which is excluded from Git.

## 1. Fork the teacher's repository

1. Sign in to GitHub.
2. Open <https://github.com/bhaski-alagala/AI-engineer-2-students>.
3. Click **Fork**.
4. Select your GitHub account and click **Create fork**.

You now have your own copy. Changes you make to your fork do not change the teacher's original repository.

## 2. Download your fork

Open PowerShell, Windows Terminal, or a Linux terminal. Replace `YOUR-GITHUB-USERNAME` with your GitHub username:

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/AI-engineer-2-students.git
cd AI-engineer-2-students/homelab-portal
```

You can also download the repository using GitHub's **Code → Download ZIP** option, extract it, and open the `homelab-portal` folder in VS Code. Git clone is recommended because it makes future updates easier.

## 3. Requirements

- Python 3.10 or newer
- Git (recommended)
- Internet access for the initial Python package installation
- Proxmox VE only if you want the optional live integration

**PostgreSQL is not required for the first run.** The app creates a local SQLite database automatically.

## 4. Install on Ubuntu / Debian

From inside the `homelab-portal` directory:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
chmod +x scripts/*.sh
./scripts/setup_ubuntu.sh
```

The script creates a virtual environment named `.venv`, installs dependencies, and creates `.env` from `.env.example` if it does not already exist.

## 5. Start the application

```bash
./scripts/run.sh
```

Open:

- Same computer: <http://127.0.0.1:8080>
- Another computer on your LAN: `http://SERVER-IP:8080`
- API documentation: <http://127.0.0.1:8080/docs>

Press **Ctrl+C** in the terminal to stop the development server.

## 6. Install on Windows

Install Python 3.10+ and Git. Open PowerShell in the `homelab-portal` directory:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\setup_windows.ps1
```

Start the application:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8080
```

Open <http://127.0.0.1:8080>.

## 7. Optional: connect to Proxmox

The portal works without Proxmox credentials. Without them, you can still manage your server inventory and web links; live status and power controls remain unavailable.

1. In the `homelab-portal` directory, open `.env`.
2. Set `PROXMOX_HOST` to your Proxmox IP address or DNS name only. Do not include `https://` or port `8006`.
3. Set `PROXMOX_NODE` to the exact Proxmox node name.
4. Create a dedicated Proxmox API token with only the permissions needed for this lab.
5. Add the API user, token name and token secret to `.env`.
6. Set `PROXMOX_PORTAL_VMID` to this portal's CT VMID if it runs inside a Proxmox container. The bulk start/shutdown action will then skip the portal itself.

Example only — replace these values with your own:

```dotenv
PROXMOX_HOST=192.168.0.3
PROXMOX_NODE=ai
PROXMOX_USER=student-api@pve
PROXMOX_TOKEN_NAME=homelab-portal
PROXMOX_TOKEN_SECRET=YOUR_OWN_TOKEN_SECRET
PROXMOX_VERIFY_SSL=false
PROXMOX_PORTAL_VMID=205
```

The example disables TLS certificate verification for a private lab using Proxmox's default self-signed certificate. Use `true` if your machine trusts the Proxmox certificate.

**Never commit or share a real Proxmox token.** Do not paste it into README files, Python files, screenshots or classroom chat. The `.env` file is ignored by Git. If a token is exposed, revoke it in Proxmox immediately and create a replacement.

## 8. Optional: use PostgreSQL

SQLite is simplest for student practice. To use PostgreSQL instead:

1. Install and start PostgreSQL.
2. Create a database and a dedicated database user.
3. Update `DATABASE_URL` in `.env`:

```dotenv
DATABASE_URL=postgresql+psycopg2://homelab_user:URL_ENCODED_PASSWORD@127.0.0.1:5432/homelab
```

URL-encode special characters in the password. Restart the application after changing `.env`. Tables are created automatically at startup; this project does not currently include database migration tooling.

## 9. Add lab servers and links

The database starts empty. Open the dashboard and select **Add Server**. Enter the VMID/CTID, hostname, IP address, role and status. For live Proxmox status, the VMID must refer to an LXC container on the configured Proxmox node.

Use the **Web Links** page to add links to services such as Proxmox, Grafana or Portainer. Dynamic IP links require Proxmox integration and a VMID.

## 10. Useful commands

| Task | Command |
|---|---|
| Install on Ubuntu | `./scripts/setup_ubuntu.sh` |
| Start | `./scripts/run.sh` |
| Stop | `Ctrl+C` |
| Health check | `http://127.0.0.1:8080/health` |
| API docs | `http://127.0.0.1:8080/docs` |
| Update packages | `.venv/bin/pip install -r requirements.txt` |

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
├── scripts/
│   ├── run.sh
│   ├── setup_ubuntu.sh
│   └── setup_windows.ps1
├── static/
├── templates/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Student practice checklist

- [ ] Fork the repository.
- [ ] Clone your fork.
- [ ] Open `homelab-portal` in VS Code.
- [ ] Run the Ubuntu or Windows setup.
- [ ] Start the FastAPI application.
- [ ] Add at least two lab servers.
- [ ] Add one web link.
- [ ] Explore the API documentation at `/docs`.
- [ ] (Optional) Configure Proxmox API access.
- [ ] Make a small change, commit it and push it to your fork.

## License and reuse

No open-source license has been added yet. Use this repository for the classroom exercise and ask the repository owner before redistributing or reusing it outside the class.
