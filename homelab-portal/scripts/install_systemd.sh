#!/usr/bin/env bash
set -euo pipefail

if [[ "${EUID}" -ne 0 ]]; then
  echo "Please run with sudo: sudo ./scripts/install_systemd.sh"
  exit 1
fi

SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INSTALL_DIR="/opt/homelab-portal"
SERVICE_USER="homelabportal"

apt-get update
apt-get install -y python3 python3-venv python3-pip

if ! id "$SERVICE_USER" >/dev/null 2>&1; then
  useradd --system --home-dir "$INSTALL_DIR" --no-create-home \
    --shell /usr/sbin/nologin "$SERVICE_USER"
fi

mkdir -p "$INSTALL_DIR" /var/lib/homelab-portal
if [[ "$SOURCE_DIR" != "$INSTALL_DIR" ]]; then
  cp -a "$SOURCE_DIR/." "$INSTALL_DIR/"
fi

cd "$INSTALL_DIR"
if [[ ! -f .env ]]; then
  cp .env.example .env
fi

python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

chown -R root:"$SERVICE_USER" "$INSTALL_DIR"
chmod -R g+rX "$INSTALL_DIR"
chmod 640 "$INSTALL_DIR/.env"
chown root:"$SERVICE_USER" "$INSTALL_DIR/.env"
chown "$SERVICE_USER":"$SERVICE_USER" /var/lib/homelab-portal
chmod 750 /var/lib/homelab-portal

cat >/etc/systemd/system/homelab-portal.service <<EOF
[Unit]
Description=AI Home Lab Control Center
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=$SERVICE_USER
Group=$SERVICE_USER
WorkingDirectory=$INSTALL_DIR
EnvironmentFile=$INSTALL_DIR/.env
Environment=DATABASE_URL=sqlite:////var/lib/homelab-portal/homelab.db
Environment=ENABLE_PROXMOX_POWER_ACTIONS=false
ExecStart=$INSTALL_DIR/.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8080
Restart=on-failure
RestartSec=5
StateDirectory=homelab-portal
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/homelab-portal

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable --now homelab-portal
echo
echo "HomeLab Portal service installed and started."
echo "Open: http://<SERVER-IP>:8080"
echo "Check: sudo systemctl status homelab-portal"
echo "Logs:  sudo journalctl -u homelab-portal -f"
