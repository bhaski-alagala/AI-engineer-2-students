# Instructor Pre-Class Validation Checklist

This checklist is for validating the course on the real Proxmox lab VM before students use it.

> **Execution status:** This repository contains the teaching guide and example commands. The commands in this checklist must be run on the instructor's Proxmox VM. A successful GitHub upload does not mean the VM labs have already been executed.

## A. Confirm the host can run the lab VM

On the Proxmox host, check resources before creating the VM:

```bash
pveversion -v
free -h
lscpu
df -h
lsblk
```

Confirm:
- [ ] Enough free RAM remains for Proxmox and existing VMs after allocating 8 GiB to the Docker lab VM.
- [ ] The selected storage has room for the 64 GiB OS disk and optional data disk.
- [ ] The intended bridge (commonly `vmbr0`) is connected to the correct network.
- [ ] VM ID is unused and the ISO is available.

Suggested course VM: 4 vCPU, 8 GiB RAM, 64 GiB OS disk, optional separate 100 GiB data disk, VirtIO NIC. These are recommended lab settings, not automatic requirements. On a 32 GiB host, run this one lab VM first and avoid several simultaneous model downloads.

## B. Verify the Ubuntu guest

Inside the VM:

```bash
hostnamectl
cat /etc/os-release
uname -r
lscpu
free -h
df -h
lsblk
ip -br address
ip route
```

- [ ] Ubuntu Server 24.04 LTS is installed.
- [ ] Network connectivity and DNS work.
- [ ] SSH works from the instructor workstation.
- [ ] QEMU Guest Agent is installed and active.
- [ ] System is updated.
- [ ] A clean Proxmox snapshot exists.

## C. Validate Docker installation

Run the exact installation steps in Chapter 03, then:

```bash
sudo systemctl is-active docker
sudo docker version
sudo docker info
sudo docker compose version
sudo docker buildx version
sudo docker run --rm hello-world
```

- [ ] Docker daemon is active.
- [ ] Client and server versions are visible.
- [ ] Compose plugin works.
- [ ] Buildx works.
- [ ] hello-world prints the success message.

## D. Validate each core lab

### Chapter 04 — images and containers

```bash
sudo docker pull nginx:alpine
sudo docker image ls
sudo docker run -d --name preclass-web -p 18080:80 nginx:alpine
sudo docker ps
curl -I http://localhost:18080
sudo docker inspect preclass-web
sudo docker logs preclass-web
sudo docker rm -f preclass-web
```

- [ ] Pull succeeds.
- [ ] Container starts.
- [ ] HTTP returns a response.
- [ ] Inspect and logs return useful output.
- [ ] Cleanup succeeds.

### Chapter 05 — networking

```bash
sudo docker network create preclass-net
sudo docker run -d --name preclass-nginx --network preclass-net nginx:alpine
sudo docker run --rm --network preclass-net busybox:1.36 nslookup preclass-nginx
sudo docker rm -f preclass-nginx
sudo docker network rm preclass-net
```

- [ ] User-defined bridge is created.
- [ ] Container name resolves from a peer container.
- [ ] Cleanup succeeds.

### Chapter 06 — troubleshooting and logs

Start a test service on a known-free port. Attempting to publish a second service on the same port should return a port allocation error. Record the exact error and fix by selecting another host port.

```bash
sudo docker run -d --name preclass-one -p 18081:80 nginx:alpine
sudo docker run -d --name preclass-two -p 18081:80 nginx:alpine
sudo docker ps -a
sudo docker logs preclass-one
sudo docker rm -f preclass-one preclass-two
```

- [ ] Expected port conflict reproduced.
- [ ] Students can identify which container started.
- [ ] Cleanup succeeds.

### Chapter 07 — persistent data

```bash
sudo docker volume create preclass-data
sudo docker run --rm -v preclass-data:/data alpine:3.20 sh -c 'echo persistent-test > /data/check.txt'
sudo docker run --rm -v preclass-data:/data alpine:3.20 cat /data/check.txt
sudo docker volume inspect preclass-data
```

- [ ] Data written by the first container is visible to the second.
- [ ] Backup and restore steps work.
- [ ] Data is not deleted by routine container cleanup.

### Chapter 08 — Compose

- [ ] Run `docker compose config` in the example project folder.
- [ ] Run `docker compose up -d`.
- [ ] Verify services with `docker compose ps`.
- [ ] Inspect with `docker compose logs`.
- [ ] Run `docker compose down` and confirm volumes remain.
- [ ] Verify persistent data after bringing the stack back up.

### Chapter 09 — AI CPU lab

Ollama model downloads can consume significant disk space and memory. Run this only after checking VM resources and choosing a small suitable model.

```bash
free -h
df -h
sudo docker volume create preclass-ollama
sudo docker run -d --name preclass-ollama -p 127.0.0.1:11435:11434 -v preclass-ollama:/root/.ollama ollama/ollama
curl http://127.0.0.1:11435/api/tags
sudo docker logs --tail 50 preclass-ollama
```

- [ ] Container starts.
- [ ] API responds locally.
- [ ] Model pull succeeds for the selected model.
- [ ] Model inference completes within acceptable classroom time.
- [ ] Data remains in the named volume after container recreation.

Do not require GPU inference for the baseline course. GPU labs require compatible hardware, driver setup, VM passthrough, and NVIDIA Container Toolkit or an appropriate vendor stack.

## E. Classroom LAN and safety checks

- [ ] Confirm students can reach the published web demo from their own network.
- [ ] Confirm only intended ports are reachable.
- [ ] Keep databases and model administration ports private.
- [ ] Test the host firewall behavior; Docker-published ports may interact with firewall rules differently than expected.
- [ ] Do not put API keys, passwords, or real student data in examples.
- [ ] Ensure no example requires `--privileged` or Docker socket mounting.
- [ ] Confirm cleanup commands do not remove persistent data.

## F. Record actual results

Fill this in after each test on the real VM.

| Lab | Tested by | Date | Result | Notes / error observed |
|---|---|---|---|---|
| Proxmox VM | | | Not tested | |
| Docker install | | | Not tested | |
| Images / containers | | | Not tested | |
| Networking | | | Not tested | |
| Logs / troubleshooting | | | Not tested | |
| Volumes / backup | | | Not tested | |
| Compose | | | Not tested | |
| Ollama CPU | | | Not tested | |
| LAN access / firewall | | | Not tested | |

Do not change a status to PASS until the command has been run and the expected result has been observed.
