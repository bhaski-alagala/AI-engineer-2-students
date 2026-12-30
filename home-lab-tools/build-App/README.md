# Bhaskar's Whiteboard

A standalone, self-hosted student whiteboard. This version does **not** use Excalidraw or an Excalidraw container/image. It includes a board gallery, create/open/delete boards, drawing tools, undo/redo, PNG export, and server-side persistence using SQLite.

## What changed

The earlier project was only a branded copy of the Excalidraw static frontend. Its canvas data lived in each browser's local storage, and the app did not have its own board-management API or database. The new app uses a small Flask API and stores board records and drawing data in SQLite under a persistent Docker volume.

## Requirements

- Ubuntu Server VM (2 vCPU, 2 GB RAM, 10 GB disk)
- Docker Engine and Docker Compose plugin
- LAN connectivity from student devices

## How to test on your Ubuntu VM

First, check out the new branch:

```bash
cd ~/AI-engineer-2-students

git fetch origin
git checkout whiteboard-v2
git pull origin whiteboard-v2

cd home-lab-tools/build-App
```

Build and run:

```bash
sudo docker compose up -d --build

sudo docker compose ps
```

Open the whiteboard in your browser:

`http://192.168.0.20:3000`

After confirming that the whiteboard is working, share your next improvement requests. We will use your feedback to plan and implement the next features.

## Install with Docker Compose

```bash
git clone https://github.com/bhaski-alagala/AI-engineer-2-students.git
cd AI-engineer-2-students/home-lab-tools/build-App
sudo docker compose up -d --build
sudo docker compose ps
```

Open `http://VM-IP:3000` from a browser. Run `hostname -I` to find the VM IP.

The build uses Python, Flask and Gunicorn. It does not pull `excalidraw/excalidraw`.

## First test

1. Open the site and click **New board**.
2. Enter a board name and select **Create board**.
3. Draw using Pen, Line, Rectangle, Ellipse, Arrow or Text.
4. Refresh the browser. The board should remain in the gallery.
5. Reopen it and confirm the drawing remains.
6. Try Undo, Redo and Export PNG.

## Data persistence and backup

SQLite is stored in the named Docker volume `whiteboard-data`. It survives container replacement and `docker compose down`. Do not use `docker compose down -v` unless you intend to delete all boards.

Check the actual volume name:

```bash
sudo docker volume ls | grep whiteboard
```

Back up the volume while the application is stopped (replace the volume name if Compose prefixed it differently):

```bash
sudo docker compose stop
sudo docker run --rm -v build-app_whiteboard-data:/data:ro -v "$PWD":/backup alpine tar czf /backup/whiteboard-data-backup.tar.gz -C /data .
sudo docker compose start
```

Useful commands:

```bash
sudo docker compose logs -f whiteboard
sudo docker compose restart whiteboard
sudo docker compose down
sudo docker compose up -d --build
curl http://localhost:3000/api/health
```

Expected health response: `{"status":"ok"}`.

## Kubernetes (K3s) — single-node learning deployment

The app uses SQLite. The manifests intentionally use **one replica** and a persistent volume claim. Do not scale this Deployment across multiple pods/nodes: independent pods must not each write to a separate local SQLite database. For a multi-node / production classroom setup, migrate to PostgreSQL and shared storage.

Build and import the image on the K3s node:

```bash
sudo docker build -t bhaskar-whiteboard:2.0 .
sudo docker save bhaskar-whiteboard:2.0 | sudo k3s ctr images import -
```

Apply manifests and verify:

```bash
sudo k3s kubectl apply -f k8s/
sudo k3s kubectl get pods,pvc,svc
```

Open `http://VM-IP:30080`.

```bash
sudo k3s kubectl logs deploy/whiteboard
sudo k3s kubectl describe pod -l app=whiteboard
```

The PVC uses the default K3s local-path provisioner on a single-node lab. Back up the PV's data directory on the node.

## Firewall

On a trusted LAN, allow only your local subnet (change the subnet to match your network):

```bash
sudo ufw allow from 192.168.0.0/24 to any port 3000 proto tcp
```

For K3s use NodePort `30080`.

## Current scope and next steps

This is a foundational classroom whiteboard, not yet a real-time collaborative application. It has no login/roles, live cursors, simultaneous editing, per-student private workspaces or TLS. Anyone who can reach it can view and edit the boards. Keep it on a trusted LAN until authentication and access controls are added. A sensible next milestone is student/teacher accounts, followed by PostgreSQL and live collaboration.

---

**Prepared by Bhaskar · Bhaskar's Home Lab · 2026**


## Diagram Studio update

Test this development version on the Ubuntu VM:

```bash
cd ~/AI-engineer-2-students
git fetch origin
git checkout whiteboard-v3-diagram-studio
git pull origin whiteboard-v3-diagram-studio
cd home-lab-tools/build-App
sudo docker compose up -d --build
sudo docker compose ps
```

Open `http://192.168.0.20:3000` (replace the address if your VM has a different IP).

This branch adds a larger browser workspace, a scrollable drawing palette, flowchart and IT/network shapes (cloud, decision, triangle, document, database, server, computer, router and firewall), colour swatches and the native colour picker, multiple pages per board, and a canvas that grows when drawing approaches its right or bottom edge. Existing boards using the older single-page data format remain readable.

### Handwriting recognition status

Freehand pen strokes are currently stored as vector strokes. Automatic conversion of handwriting into editable text requires a handwriting-recognition engine (not just a basic drawing canvas or printed-text OCR). This feature is not yet implemented. It needs a suitable recognition model and testing for the languages and handwriting styles used by students; do not treat it as available in this version.
