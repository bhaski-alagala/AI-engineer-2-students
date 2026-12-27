# Install Docker Engine and Docker Compose on Ubuntu

**Audience:** Students using Ubuntu Server 22.04 LTS or 24.04 LTS  
**Purpose:** Install Docker Engine and the Docker Compose plugin from the Docker APT package repository.  
**Important:** This guide contains the complete classroom procedure. Follow the steps in order.

---

## 1. Learning objectives

After completing this practical, students should be able to:

- Identify their Ubuntu release and CPU architecture.
- Explain why APT repositories use a signing key.
- Add a package repository.
- Install Docker Engine, the Docker CLI and Docker Compose.
- Start and enable the Docker service.
- Verify the installation with a test container.
- Explain why access to the Docker socket is highly privileged.

## 2. Before installation

Log in to the Ubuntu CT or server using an account with `sudo` privileges.

Check the Ubuntu release:

```bash
cat /etc/os-release
```

Check the CPU architecture:

```bash
dpkg --print-architecture
```

This lab expects a supported 64-bit Ubuntu release and normally an `amd64` Proxmox host.

Update the package index:

```bash
sudo apt update
sudo apt upgrade -y
```

If a kernel update is installed, schedule a reboot before continuing when required.

## 3. Remove conflicting packages

Ubuntu or an earlier lab may have installed a different Docker package. Check for common conflicting packages:

```bash
for pkg in docker.io docker-compose docker-compose-v2 docker-doc docker-buildx podman-docker containerd runc; do
    if dpkg-query -W -f='${Status}' "$pkg" 2>/dev/null | grep -q "install ok installed"; then
        echo "Removing conflicting package: $pkg"
        sudo apt remove -y "$pkg"
    fi
done
```

This removes installed conflicting packages only. It does not intentionally delete Docker images, containers or volumes.

## 4. Install repository prerequisites

```bash
sudo apt update
sudo apt install -y ca-certificates curl
```

Create the directory used to store APT repository signing keys:

```bash
sudo install -m 0755 -d /etc/apt/keyrings
```

## 5. Add Docker's signing key

Download the Docker repository signing key:

```bash
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc
```

Allow APT to read the key:

```bash
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

**What did we do?**

- Downloaded the repository's public signing key.
- Stored it in the system APT keyring directory.
- Allowed APT to verify packages signed by the repository's corresponding private key.

Never replace this step by blindly trusting an unknown package or script.

## 6. Add the Docker APT repository

Create the repository configuration:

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

Refresh the package index:

```bash
sudo apt update
```

Inspect the available Docker Engine package:

```bash
apt-cache policy docker-ce
```

You should see a candidate package version.

## 7. Install Docker Engine and Compose

Install the engine, command-line tools, container runtime, Buildx and Compose plugin:

```bash
sudo apt install -y \
  docker-ce \
  docker-ce-cli \
  containerd.io \
  docker-buildx-plugin \
  docker-compose-plugin
```

**Package purpose**

| Package | Purpose |
|---|---|
| `docker-ce` | Docker Engine service |
| `docker-ce-cli` | Docker command-line interface |
| `containerd.io` | Container runtime |
| `docker-buildx-plugin` | Image build functionality |
| `docker-compose-plugin` | `docker compose` commands |

## 8. Start Docker automatically

Start Docker now:

```bash
sudo systemctl start docker
```

Enable Docker at system startup:

```bash
sudo systemctl enable docker
```

Check service status:

```bash
sudo systemctl status docker --no-pager
```

Expected result: the service should show `active (running)`.

Check containerd:

```bash
sudo systemctl status containerd --no-pager
```

## 9. Verify the installation

Check Docker Engine:

```bash
sudo docker --version
```

Check Docker Compose:

```bash
sudo docker compose version
```

Check Docker information:

```bash
sudo docker info
```

Run the test container:

```bash
sudo docker run hello-world
```

The test image should print a message confirming that Docker can download and run a container.

List containers:

```bash
sudo docker ps -a
```

The `hello-world` container normally exits after printing its message. This is expected.

## 10. Run Docker commands as a student

For this course, the recommended approach is to use `sudo`:

```bash
sudo docker ps
sudo docker images
sudo docker compose version
```

**Security warning:** Membership in the `docker` group grants access to the Docker daemon and can provide root-equivalent control of the host. Do not add students to this group on a shared or sensitive server without understanding the security consequences.

Do not expose the Docker daemon on a TCP port for this lab.

## 11. Check Docker after a reboot

Reboot only when your instructor or lab schedule permits:

```bash
sudo reboot
```

After reconnecting:

```bash
sudo systemctl is-enabled docker
sudo systemctl is-active docker
sudo docker run hello-world
```

Expected results:

- Docker is enabled.
- Docker is active.
- The test container runs successfully.

## 12. Troubleshooting

### Docker service is not running

```bash
sudo systemctl status docker --no-pager
sudo journalctl -u docker -n 100 --no-pager
sudo systemctl restart docker
```

### Docker Compose command is not found

```bash
sudo apt update
sudo apt install -y docker-compose-plugin
sudo docker compose version
```

### Permission denied when running Docker

Use `sudo`:

```bash
sudo docker ps
```

Do not solve a permission problem by making the Docker socket world-writable.

### APT cannot find docker-ce

Check the repository file and package index:

```bash
cat /etc/apt/sources.list.d/docker.sources
sudo apt update
apt-cache policy docker-ce
```

Confirm that the Ubuntu release and CPU architecture are supported and that the CT has working DNS and internet access.

### Docker fails inside a Proxmox LXC

Check the CT settings on the Proxmox host:

- The CT is unprivileged.
- Nesting is enabled.
- Keyctl is enabled.
- The CT has been fully stopped and started after feature changes.

Read the separate [Proxmox CT preparation guide](./PROXMOX-CT-DOCKER-SETUP.md).

Do not immediately convert the CT to privileged mode or disable security controls to bypass an error. If Docker still cannot run reliably, use a dedicated Ubuntu virtual machine for the Docker lab.

## 13. Student practical exercises

1. Find the Ubuntu release and architecture.
2. Explain the purpose of the APT signing key.
3. Identify the five Docker packages installed in this lab.
4. Explain the difference between Docker Engine and Docker Compose.
5. Check whether Docker is enabled at boot.
6. Run the `hello-world` container.
7. Find the exited test container using `docker ps -a`.
8. Explain why students should not casually receive Docker group membership.

## 14. Completion checklist

- [ ] Ubuntu release and architecture checked.
- [ ] Conflicting packages checked.
- [ ] APT prerequisites installed.
- [ ] Docker signing key installed.
- [ ] Docker APT repository configured.
- [ ] Docker Engine and Compose installed.
- [ ] Docker service enabled and running.
- [ ] `docker run hello-world` successful.
- [ ] Docker service verified after reboot.

**Next practical:** [Build and run the HomeLab Portal using Docker](./DOCKER-LAB.md).
