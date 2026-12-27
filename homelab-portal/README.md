# HomeLab Portal

A student project for learning FastAPI, PostgreSQL, and Proxmox LXC management.

## Folder contents

- `app/` — application modules
- `templates/` — Jinja2 pages
- `static/` — CSS assets
- `scripts/` — setup and run scripts
- `deploy/` — example systemd unit

## Current publication status

The repository currently contains the templates, static assets, setup scripts, systemd example, and Proxmox API helper. The complete runtime source (`app/main.py`, database/models modules) has not yet been included, so this commit organizes the existing files but is not yet a complete clone-and-run release. Those files must be added from the working CT before students can launch it.

## Setup (once the complete source is published)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your own PostgreSQL and Proxmox details
./scripts/run.sh
```

Never commit `.env` or real Proxmox API tokens.
