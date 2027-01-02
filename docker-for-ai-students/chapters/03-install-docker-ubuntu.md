# Chapter 03 — Install Docker on Ubuntu

**Week 1 · Sunday · Main installation lab**

## 3.1 Before installing

Log in to the Ubuntu VM created in Chapter 01. Run:

```bash
cat /etc/os-release
uname -m
df -h
free -h
sudo apt update
sudo apt upgrade -y
sudo hostnamectl set-hostname docker-lab
hostname
hostnamectl status
cat /etc/hostname
sudo cat /etc/netplan/50-cloud-init.yaml
sudo cp -a /etc/netplan/50-cloud-init.yaml /etc/netplan/50-cloud-init.yaml.bak
sudo ls -l /etc/netplan/
sudo nano /etc/netplan/50-cloud-init.yaml
network:
  version: 2
  ethernets:
    enp6s18:
      dhcp4: false
      addresses:
        - 192.168.0.10/24
      routes:
        - to: default
          via: 192.168.0.1
      nameservers:
        addresses:
          - 192.168.0.1
          - 1.1.1.1
Save in Nano with Ctrl+O, Enter, then Ctrl+X. YAML indentation matters: use spaces, not tabs.

sudo netplan generate
sudo netplan get

sudo netplan try
OR
Apply using sudo netplan apply
```

For this course use a supported 64-bit Ubuntu Server release. The official Docker Ubuntu guide currently lists Ubuntu 24.04 LTS and 22.04 LTS among supported releases. Re-check the official guide when teaching because support changes.

## 3.2 Install from Docker's official APT repository

Use the official repository method rather than an unknown installation script.

### Step 1 — remove conflicting packages (only if present)

```bash
sudo apt remove -y docker.io docker-doc docker-compose docker-compose-v2 podman-docker containerd runc
```

This removes packages, not an automatic cleanup of all Docker data. If this is an existing machine, inspect it first and do not remove packages blindly.

### Step 2 — update and install prerequisites

```bash
sudo apt update
sudo apt install -y ca-certificates curl
```

### Step 3 — add Docker's official signing key

```bash
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

### Step 4 — add the official repository

```bash
sudo tee /etc/apt/sources.list.d/docker.sources > /dev/null <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
```

### Step 5 — install Engine, CLI, containerd, Buildx, and Compose plugin

```bash
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

### Step 6 — enable and verify Docker

```bash
sudo systemctl enable --now docker
sudo systemctl status docker --no-pager
sudo docker run hello-world
```

Expected: Docker downloads the small test image if necessary, creates a container, prints a success message, and exits.

## 3.3 Should we add our user to the docker group?

The Docker group gives users powerful control over the Docker daemon. On a typical rootful Docker installation, membership can effectively grant root-level control of the host. Do not add student accounts to this group on shared or production systems without understanding the security implications.

For the dedicated classroom VM, an instructor may choose to demonstrate:

```bash
sudo usermod -aG docker "$USER"
```

Then sign out and sign in again (or start a new login session). Verify:

```bash
docker run hello-world
```

If you do not want to grant that access, continue using `sudo docker ...`.

## 3.4 Check installed components

```bash
docker --version
docker compose version
docker buildx version
docker version
docker info
```

## 3.5 Start, stop, and restart Docker

```bash
sudo systemctl is-active docker
sudo systemctl stop docker
sudo systemctl start docker
sudo systemctl restart docker
sudo systemctl status docker --no-pager
```

Stopping the daemon affects Docker containers on this host. Use only on the lab VM when students are not running important work.

## 3.6 First useful container — web server

Start Nginx:

```bash
sudo docker run -d --name first-web -p 8080:80 nginx:alpine
sudo docker ps
```

Open a browser to `http://VM-IP:8080` from a machine allowed to reach the VM. Replace `VM-IP` with the address found using `ip -br address`.

Check response from Ubuntu:

```bash
curl -I http://localhost:8080
```

Stop and remove the test container:

```bash
sudo docker stop first-web
sudo docker rm first-web
```

## 3.7 Understand the command

```bash
docker run -d --name first-web -p 8080:80 nginx:alpine
```

- `run`: create and start a container.
- `-d`: run in the background.
- `--name`: give it a friendly name.
- `-p 8080:80`: map host TCP port 8080 to container TCP port 80.
- `nginx:alpine`: image name and tag.

```mermaid
flowchart LR
  B[Student browser] -->|VM-IP:8080| H[Ubuntu host port 8080]
  H -->|published port| C[Container port 80]
  C --> N[Nginx web server]
```

## 3.8 Common installation problems

| Symptom | First checks |
|---|---|
| Package not found | Check Ubuntu release, repository file, architecture, and `sudo apt update`. |
| Docker service inactive | `sudo systemctl status docker` and `sudo journalctl -u docker -n 100 --no-pager`. |
| Permission denied | Try `sudo docker ps`; inspect socket permissions and group membership. |
| Cannot access browser page | Check `docker ps`, `docker logs first-web`, `ss -lntp`, VM IP, Proxmox bridge, and firewall. |
| Port already allocated | Choose another host port, for example `-p 8081:80`. |

## 3.9 Lab checklist

- [ ] Docker service is active.
- [ ] `docker version` displays client and server information.
- [ ] `docker compose version` works.
- [ ] `hello-world` completes successfully.
- [ ] Nginx is reachable on port 8080.
- [ ] Student can explain host port versus container port.

## 3.10 Review

1. Why do we use Docker's official APT repository?
2. What is the Docker daemon?
3. What does `-d` mean?
4. What does `-p 8080:80` mean?
5. Why is Docker group membership powerful?
