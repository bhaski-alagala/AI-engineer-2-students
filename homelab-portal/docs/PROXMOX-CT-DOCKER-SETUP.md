# Prepare a Proxmox LXC Container for Docker

**Audience:** Students and instructors using Proxmox VE  
**Purpose:** Create a dedicated Ubuntu LXC container for Docker Engine and the HomeLab Portal practical.

> **Important:** Docker inside an LXC container is nested containerization. It is suitable for this controlled teaching lab when configured carefully. For production workloads or when LXC compatibility becomes a problem, use a dedicated virtual machine instead.

---

## Instructor-tested CT configuration

The instructor has created and booted the following reference container successfully. Students can use it as a known-good example, but must choose a free CT ID and IP address in their own Proxmox network.

| Setting | Verified value |
|---|---|
| CT ID | `139` |
| Hostname | `docker-lab` |
| Proxmox node | `ai` |
| OS | Ubuntu Server `24.04.5 LTS` |
| Architecture | `amd64` |
| Container | Unprivileged (`unprivileged: 1`) |
| CPU | 2 cores |
| Memory | 4096 MiB (4 GB) |
| Swap | 2048 MiB (2 GB) |
| Root disk | 20 GB |
| Network bridge | `vmbr0` |
| Static IPv4 | `192.168.0.6/24` |
| Gateway | `192.168.0.1` |
| LXC features | `fuse=1,keyctl=1,nesting=1` |
| Proxmox host kernel | `7.0.2-6-pve` |

The instructor verified that the CT received `192.168.0.6/24`, had the default route via `192.168.0.1`, and had approximately 4 GB available memory at first boot. The address `192.168.0.6` is an example from this lab and must not be reused unless it is confirmed free on your network.

### Verified Proxmox configuration

Run on the Proxmox host:

```bash
pct config 139
```

Expected key settings (the MAC address and storage volume may differ on another installation):

```text
arch: amd64
cores: 2
features: fuse=1,keyctl=1,nesting=1
hostname: docker-lab
memory: 4096
net0: name=eth0,bridge=vmbr0,firewall=1,gw=192.168.0.1,hwaddr=BC:24:11:98:CD:A1,ip=192.168.0.6/24,type=veth
ostype: ubuntu
rootfs: local-lvm:vm-139-disk-0,size=20G
swap: 2048
unprivileged: 1
```

## 1. Proposed CT specification

Create a separate CT for the Docker practical. Do not change the existing HomeLab Portal CT just to experiment with Docker.

| Setting | Recommended value |
|---|---|
| CT hostname | `docker-lab` |
| CT ID | Choose an unused ID (classroom example: `139`) |
| Operating system | Ubuntu Server 24.04 LTS |
| Architecture | amd64 |
| Container type | Unprivileged |
| CPU | 2 cores |
| Memory | 4096 MiB (4 GB) |
| Swap | 2048 MiB (2 GB) |
| Root disk | 20 GB |
| Storage | Your available Proxmox storage |
| Network bridge | `vmbr0` |
| IPv4 | Static address not already in use |
| Gateway | Your LAN router (example: `192.168.0.1`) |
| DNS | Your router or approved DNS resolver |
| Start at boot | Optional |

### Smaller lab option

If host resources are limited, start with 2 CPU cores, 2 GB RAM and 12 GB disk. The recommended 4 GB RAM and 20 GB disk provide more headroom for image builds and additional exercises.

Do not allocate resources that your Proxmox host does not have available.

## 2. Select a free static IP address

Your home LAN uses the `192.168.0.0/24` network. You have reserved or manually assigned addresses in part of the range `192.168.0.2–192.168.0.99`.

Before creating the CT:

1. Check your router's DHCP reservations and manually assigned addresses.
2. Check the IP inventory in your HomeLab Portal.
3. Choose an unused address.
4. Confirm that the address is not assigned to another device.
5. Configure the same address in the Proxmox CT network settings.

Do not copy an example IP from this guide without checking that it is free.

Example network format (replace the example address):

- IPv4/CIDR: `192.168.0.X/24`
- Gateway: `192.168.0.1`
- Bridge: `vmbr0`

## 3. Create the CT in Proxmox

In the Proxmox web interface:

1. Select your Proxmox node.
2. Open the local storage that holds CT templates.
3. Open **CT Templates**.
4. Download an Ubuntu Server 24.04 LTS template if it is not already available.
5. Click **Create CT**.
6. Enter a new CT ID and hostname `docker-lab`.
7. Select the Ubuntu 24.04 template.
8. Set the root password or SSH key.
9. Set disk size to 20 GB.
10. Set CPU cores to 2.
11. Set memory to 4096 MiB and swap to 2048 MiB.
12. Configure the network bridge as `vmbr0`.
13. Enter the unused static IPv4 address and gateway.
14. Configure DNS.
15. Keep **Unprivileged container** enabled.
16. Finish creation.

Do not use the same CT ID or IP address as another existing container.

## 4. Enable the required LXC features

Docker needs nested-container support in this LXC lab.

With the CT stopped, open:

**CT → Options → Features → Edit**

Enable these options:

- **Keyctl** — checked
- **Nesting** — checked

The screenshot below shows the Proxmox Features dialog with both required options enabled. FUSE may also be enabled for this lab, as shown, but it is not one of the two required settings in this guide. Leave NFS, SMB/CIFS and Create Device Nodes disabled unless a separate exercise explicitly requires them.

![Proxmox LXC Features dialog: Keyctl and Nesting enabled](./images/proxmox-lxc-features-keyctl-nesting.svg)

Click **OK** to save the feature settings. Start (or restart) the CT after changing them.

### Alternative: Proxmox host command line

Run these commands on the Proxmox host, not inside the Ubuntu CT. Replace `<CTID>` with the ID assigned to your new CT.

Check its configuration:

```bash
pct config <CTID>
```

Stop the CT:

```bash
pct stop <CTID>
```

Enable nesting and keyctl:

```bash
pct set <CTID> -features nesting=1,keyctl=1
```

Start the CT:

```bash
pct start <CTID>
```

Check the configuration again:

```bash
pct config <CTID>
```

Confirm that the configuration includes:

```text
unprivileged: 1
features: nesting=1,keyctl=1
```

Other feature flags may also appear. Do not remove existing required flags when changing the configuration.

## 5. First boot checks inside Ubuntu

Open the CT console or connect through SSH.

Check the hostname:

```bash
hostnamectl
```

Check the OS:

```bash
cat /etc/os-release
```

Check CPU and memory:

```bash
nproc
free -h
```

Check disk:

```bash
df -h /
```

Check the assigned IP and default route:

```bash
ip -br address
ip route
```

Check gateway reachability:

```bash
ping -c 3 192.168.0.1
```

Check DNS:

```bash
getent hosts archive.ubuntu.com
```

If the IP, gateway or DNS is incorrect, fix networking before installing Docker.

## Instructor's initial Ubuntu preparation

After the first boot, the instructor ran the following preparation commands inside the CT:

```bash
apt update
apt upgrade -y

apt install -y \
    ca-certificates \
    curl \
    gnupg \
    nano \
    git \
    vim \
    net-tools
```

These packages are basic preparation tools. They do **not** install Docker yet. Continue with [Install Docker Engine and Docker Compose on Ubuntu](./DOCKER-INSTALL-UBUNTU.md) for the Docker installation practical.

The instructor also checked the release and kernel:

```bash
cat /etc/os-release
uname -r
```

Expected release family: Ubuntu 24.04 LTS (Noble). The Proxmox host supplies the container's running kernel, so `uname -r` reports the Proxmox kernel rather than a separate Ubuntu kernel.

## 6. Security requirements

Use these settings for the student lab:

- Keep the CT unprivileged.
- Enable only the required LXC features.
- Do not mount the Proxmox host root filesystem into the CT.
- Do not expose the Docker daemon over an unauthenticated TCP port.
- Use SSH keys or strong passwords.
- Keep the CT on a trusted lab network.
- Do not expose the HomeLab Portal directly to the public internet.
- Keep Proxmox API credentials out of student repositories.
- Use Proxmox firewall rules to limit access to the required lab services.

**Important Docker security concept:** A user who controls the Docker daemon can generally obtain root-level control inside the Docker host environment. Do not treat membership in the `docker` group as an ordinary low-privilege permission.

Docker-published ports can interact with host firewall rules in ways that surprise beginners. Restrict access to the lab network and verify firewall behavior instead of assuming a UFW rule alone protects every published container port.

## 7. Install Docker

Once the CT passes the checks above, follow the complete internal guide:

[Install Docker Engine and Docker Compose on Ubuntu](./DOCKER-INSTALL-UBUNTU.md)

Do not proceed to the HomeLab Portal deployment until the Docker verification commands succeed.

## 8. CT validation checklist

- [ ] Dedicated CT created.
- [ ] Ubuntu Server 24.04 LTS installed.
- [ ] Unprivileged container confirmed.
- [ ] 2 CPU cores assigned.
- [ ] 4 GB RAM assigned (or approved smaller lab allocation).
- [ ] 20 GB disk assigned (or approved smaller lab allocation).
- [ ] Free static IP assigned.
- [ ] Gateway and DNS working.
- [ ] Nesting enabled.
- [ ] Keyctl enabled.
- [ ] CT rebooted successfully.
- [ ] SSH or console access verified.
- [ ] Docker installation guide completed.
- [ ] `sudo docker run hello-world` successful.

## 9. Troubleshooting

### CT cannot start after changing features

On the Proxmox host:

```bash
pct status <CTID>
pct config <CTID>
journalctl -n 100 --no-pager
```

Review the actual error before changing configuration.

### CT has no network access

Inside the CT:

```bash
ip -br address
ip route
cat /etc/resolv.conf
```

Check the Proxmox bridge, static address, gateway, DNS and firewall configuration.

### Docker reports an operation not permitted error

1. Confirm the CT is unprivileged.
2. Confirm nesting and keyctl are enabled.
3. Confirm the CT was stopped and started after changing features.
4. Inspect Docker service logs:

```bash
sudo journalctl -u docker -n 100 --no-pager
```

5. If the problem remains, use a dedicated Ubuntu VM for Docker rather than weakening the CT security configuration.

---

**Instructor note:** This CT is a dedicated Docker teaching environment. Students should learn the difference between a Proxmox LXC container and an application container managed by Docker.
