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

## 2A. Set the Ubuntu CT hostname (optional but recommended)

These hostname and network examples are for the **Ubuntu Proxmox LXC/CT used for the HomeLab Portal**, not for an Ubuntu VM. In the HomeLab Portal example, the CT is named `docker-lab` and uses `eth0`. Adjust the name to your own CT.

Set the hostname:

```bash
sudo hostnamectl set-hostname docker-lab
hostname
hostnamectl status
cat /etc/hostname
```

If you want a fully qualified local hostname, choose a name your LAN DNS will actually publish, for example `docker-lab.local`. A hostname ending in `.local.com` is just a hostname until you also configure DNS for that name.

Check `/etc/hosts`:

```bash
sudo nano /etc/hosts
```

Keep the existing `127.0.0.1 localhost` entry. Ensure there is a matching local hostname line, for example:

```text
127.0.1.1 docker-lab
```

Do not overwrite the localhost entry. Verify:

```bash
getent hosts docker-lab
hostnamectl status
```

On Proxmox, the CT hostname can also be set in the CT configuration. Keep the Proxmox CT name and the hostname inside Ubuntu consistent. If this CT is used as a template, assign each clone a unique hostname after cloning.

## 2B. Configure a static IP for the Ubuntu CT

**Important distinction:** The HomeLab Portal deployment described in `Full-ubuntu-build.md` is an Ubuntu **LXC/CT**. Its network interface is normally `eth0` and the IP/gateway are configured in Proxmox under **CT → Network** (or in the CT configuration on the Proxmox host). The `enp6s18` Netplan example in `Full-ubuntu-build.md` belongs to a separate Ubuntu **VM**. Do not paste that VM configuration into the CT.

### Recommended method — configure the CT network in Proxmox

For the documented classroom CT example:

| Setting | Example |
|---|---|
| CT ID | `139` |
| Hostname | `docker-lab` |
| Bridge | `vmbr0` |
| CT interface | `eth0` |
| IPv4 CIDR | `192.168.0.6/24` |
| Gateway | `192.168.0.1` |

Before assigning an address, confirm it is unused and reserved/excluded from the router's DHCP pool.

1. Open the Proxmox web UI and select the Ubuntu CT.
2. Open **Network** and select `eth0`.
3. Click **Edit**.
4. Set IPv4 to **Static**.
5. Enter the unused address with prefix, for example `192.168.0.6/24`.
6. Set gateway to the actual router address, for example `192.168.0.1`.
7. Save the change.
8. Restart the CT during a maintenance window if Proxmox requires it.

You can also inspect the CT configuration on the Proxmox host:

```bash
pct config 139
```

Example network line:

```text
net0: name=eth0,bridge=vmbr0,firewall=1,gw=192.168.0.1,ip=192.168.0.6/24,type=veth
```

Inside the CT, verify:

```bash
ip -br address
ip route
ping -c 4 192.168.0.1
```

Use your own CT ID, IP address, and gateway; these are instructor-example values.

### If using Netplan inside a VM instead

Only use this alternative for a full Ubuntu VM whose interface name is actually `enp6s18`. Check `ip -br address` and `ip route`, back up the YAML, then configure the VM using the instructions in [Full-ubuntu-build.md](./Full-ubuntu-build.md). Do not use the VM's `enp6s18` interface name or address inside the LXC CT.

---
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

## 10. Run Docker commands without typing sudo (optional — trusted account only)

For the HomeLab Portal's dedicated Ubuntu LXC/CT, you may add the existing Linux login user to the `docker` group. This allows that user to run Docker commands without prefixing them with `sudo`.

**Important security warning:** Membership in the `docker` group grants control of the Docker daemon and is effectively root-level access to the CT. Only do this for a trusted administrator/instructor account on a dedicated lab CT. Do not add ordinary student accounts or users on shared/production systems. If strict privilege separation is required, keep using `sudo docker ...`.

### Step 1 — identify the current login user

Run this from the user's normal shell (not from a root shell):

```bash
whoami
id
```

### Step 2 — add the existing user to the docker group

Use `usermod` to modify the existing account. Replace the variable with your actual login username if you are not running this as that user:

```bash
DOCKER_USER="$(whoami)"
sudo usermod -aG docker "$DOCKER_USER"
```

The `-aG` options mean append the user to the supplementary group list. Do not omit `-a`; otherwise other supplementary group memberships can be removed.

**Do not use `sudo useradd -G docker $user` for an existing account.** `useradd` creates a new user; `usermod` updates an existing one.

If you are logged in as root and need to add a known user, use the literal account name, for example:

```bash
sudo usermod -aG docker bhaski
```

### Step 3 — refresh the login session

The group change does not update already-open shells. Log out completely and log back in (recommended). Alternatively, start a new shell with:

```bash
newgrp docker
```

### Step 4 — verify without sudo

```bash
id
groups
docker version
docker ps
docker images
docker compose version
docker run --rm hello-world
```

The `docker` group should appear in `id` or `groups`, and Docker commands should work without `sudo`.

If permission is still denied, log out and log back in again, then check:

```bash
getent group docker
ls -l /var/run/docker.sock
sudo systemctl is-active docker
```

Do not make the Docker socket world-writable and do not expose the Docker daemon on a TCP port to bypass permissions.

### VM versus CT note

This optional group membership step changes the Linux user's access on the machine where Docker is installed. It can apply to a dedicated Ubuntu VM or CT, but the hostname/network section above describes the HomeLab Portal CT specifically. This user-group change does not configure networking or change Proxmox VM/CT resources.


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
