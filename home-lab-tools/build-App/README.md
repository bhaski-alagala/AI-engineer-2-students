# Build App: Bhaskar's Whiteboard

An example of running [Excalidraw](https://github.com/excalidraw/excalidraw) on your home lab, first with Docker and then with Kubernetes (K3s).

**You need:** an Ubuntu VM on Proxmox (2 vCPU, 4 GB RAM, 30 GB disk), internet access and `sudo`.

| File | Purpose |
|---|---|
| `Dockerfile` | Official Excalidraw image plus the board name |
| `brand.sh` | Adds the name to the tab title and the page |
| `docker-compose.yml` | Runs it with Docker |
| `k8s/pod.yaml` | One Pod |
| `k8s/service.yaml` | Opens the Pod on port 30080 |
| `k8s/deployment.yaml` | Self-healing version with 2 Pods |

## Part 1: Docker

1. Install Docker ([guide](../../homelab-portal/docs/DOCKER-INSTALL-UBUNTU.md)).
2. Get the files:
   ```bash
   git clone https://github.com/bhaski-alagala/AI-engineer-2-students.git
   cd AI-engineer-2-students/home-lab-tools/build-App
   ```
3. Build and start:
   ```bash
   sudo docker compose up -d --build
   sudo docker compose ps
   ```
4. Open `http://VM-IP:3000`. You should see **Bhaskar's Whiteboard** at the bottom. (`hostname -I` shows the VM IP.)

**Your own name:** change `BOARD_NAME` in the `Dockerfile`, then run step 3 again. Do not use `| & < > \` in the name.

## Part 2: Kubernetes (K3s)

Use the same VM, and finish Part 1 first so the image exists.

1. Install K3s:
   ```bash
   curl -sfL https://get.k3s.io | sh -
   sudo k3s kubectl get nodes
   ```
   Wait until the node is `Ready`.
2. Copy your image from Docker into K3s (they keep separate image stores):
   ```bash
   sudo docker save bhaskar-whiteboard:1.0 | sudo k3s ctr images import -
   ```
3. Create the Pod and the Service:
   ```bash
   sudo k3s kubectl apply -f k8s/pod.yaml -f k8s/service.yaml
   sudo k3s kubectl get pods,svc
   ```
4. Open `http://VM-IP:30080`.

### Look inside

```bash
sudo k3s kubectl describe pod bhaskar-whiteboard
sudo k3s kubectl logs bhaskar-whiteboard
```

## Part 3: Pod vs Deployment

Delete the Pod. It does **not** come back:

```bash
sudo k3s kubectl delete pod bhaskar-whiteboard
```

Now use a Deployment:

```bash
sudo k3s kubectl apply -f k8s/deployment.yaml
sudo k3s kubectl get pods
```

Delete one of its Pods (copy a name from the list) and watch a new one appear:

```bash
sudo k3s kubectl delete pod POD-NAME
sudo k3s kubectl get pods
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `ErrImageNeverPull` | Repeat Part 2, step 2 |
| Page does not open | Check the VM IP, port and firewall |
| Old name still shows | Hard refresh or use a private window |

## Good to know

- Drawings are saved in **your browser**, not in the container. Export important work to a file.
- **Live collaboration** and share links still use Excalidraw's public online services, and may need HTTPS. This setup does not host them.
- This example uses the `latest` image and is for learning, not production. Do not expose it to the internet.
- With more than one K3s node, use an image registry instead of importing by hand.

## Clean up

```bash
sudo k3s kubectl delete -f k8s/deployment.yaml -f k8s/service.yaml
sudo docker compose down
```
