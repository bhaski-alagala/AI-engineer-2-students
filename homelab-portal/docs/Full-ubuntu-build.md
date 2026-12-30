# HomeLab Portal — Complete End-to-End Setup Guide

**Instructor:** Bhaskar  
**Project:** AI Home Lab Control Center / HomeLab Portal  
**Prepared:** 29 December 2026  
**Test platform:** Proxmox VE → Ubuntu LXC → Docker Engine → Docker Compose → FastAPI

This is the single end-to-end lab record for creating the container, preparing Ubuntu, installing Docker, deploying the portal, and connecting it to Proxmox with a read-only API token. Students should be able to follow this file without relying on external tutorials.

> **Important:** The IP addresses and CT values below are the instructor's verified home-lab example. Change them to match your own network. Never copy credentials or API-token secrets from screenshots. Never commit a real `.env` file.

## 1. What we are building

The portal runs as a Docker container inside an Ubuntu LXC on Proxmox. It provides a web dashboard, server inventory, web links, and optional live Proxmox status through the Proxmox API.

| Component | Instructor lab value |
|---|---|
| Proxmox host | `192.168.0.3` |
| Proxmox node name | `ai` |
| LXC ID | `139` |
| LXC hostname | `docker-lab` |
| LXC address | `192.168.0.6/24` |
| Default gateway | `192.168.0.1` |
| Portal URL | `http://192.168.0.6:8080` |
| Test Nginx URL | `http://192.168.0.6:8081` |
| Project directory | `/opt/AI-engineer-2-students/homelab-portal` |
| Docker deployment | Docker Compose |
| Database | SQLite in a named Docker volume |
| Proxmox access | Dedicated read-only user and API token |
| Power controls | Disabled (student-safe mode) |

### Architecture

```text
Student browser
    |
    | HTTP :8080
    v
Ubuntu LXC: docker-lab (192.168.0.6)
    |
    v
Docker Compose
    |
    v
homelab-portal container (FastAPI / Uvicorn)
    |
    | HTTPS API (read-only token)
    v
Proxmox VE (192.168.0.3), node: ai
```

## 2. Create the Proxmox LXC

In the Proxmox web interface, select **Create CT** and use the following example configuration.

### 2.1 General

| Setting | Value |
|---|---|
| CT ID | `139` |
| Hostname | `docker-lab` |
| Unprivileged container | Yes |
| Start at boot | Optional; enable after testing |
| Node | `ai` |

### 2.2 Template

Select the Ubuntu 24.04 standard LXC template. The tested container reported Ubuntu **24.04.5 LTS**.

### 2.3 Resources

| Resource | Value |
|---|---:|
| CPU cores | 2 |
| Memory | 4096 MB (4 GB) |
| Swap | 2048 MB (2 GB) |
| Root disk | 20 GB |
| Storage | `local-lvm` |

These are the resources used for this classroom deployment, not universal minimum requirements.

### 2.4 Network

| Setting | Value |
|---|---|
| Bridge | `vmbr0` |
| Interface name | `eth0` |
| IPv4 | `192.168.0.6/24` |
| Gateway | `192.168.0.1` |
| Firewall | Enabled |

Choose an unused static IP in your own network. Do not reuse the instructor's address if it is already assigned.

### 2.5 Container features

Under **Options → Features**, enable:

- Nesting
- Keyctl
- FUSE

The resulting Proxmox feature configuration was:

```text
features: fuse=1,keyctl=1,nesting=1
unprivileged: 1
```

Nesting is required for the Docker workload inside this LXC. Keep the container unprivileged. Do not enable privileged mode just to avoid troubleshooting.

### 2.6 Verified CT configuration

The instructor checked the configuration on the Proxmox host:

```bash
pct config 139
```

Relevant output:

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
vmid: 139
```

Start the CT and open its console.

## 3. Verify Ubuntu and network connectivity

Run these commands inside the LXC as root:

```bash
hostname
ip addr
ip route
free -h
df -h
cat /etc/os-release
uname -r
```

Expected environment:

- Hostname: `docker-lab`
- Ubuntu: `24.04.5 LTS`
- Static address: `192.168.0.6/24`
- Default route: `192.168.0.1`
- Resources: approximately 4 GB RAM and 20 GB root filesystem

Test the gateway, public IP reachability, and DNS:

```bash
ping -c 4 192.168.0.1
ping -c 4 8.8.8.8
ping -c 4 google.com
```

If the gateway ping fails, fix the LXC bridge/IP/gateway configuration before installing Docker. If the public IP works but the hostname fails, check DNS settings.


## 3A. Set the Ubuntu hostname and configure a static IPv4 address (Netplan)

This section applies to the Ubuntu 24.04 golden-image VM. Its interface is `enp6s18`, its current DHCP address is `192.168.0.108/24`, and the requested hostname is `white-board.local.com`.

### 3A.1 Understand the current configuration

The current output shows:

```text
Interface: enp6s18
Current IPv4: 192.168.0.108/24
Address type: dynamic (DHCP)
MAC address: bc:24:11:bf:89:df
```

The current Netplan file is:

```bash
sudo cat /etc/netplan/50-cloud-init.yaml
```

Current contents:

```yaml
network:
  version: 2
  ethernets:
    enp6s18:
      dhcp4: true
```

The `dhcp4: true` setting asks the DHCP server (normally your router) to lease an IPv4 address automatically.

### 3A.2 Confirm the gateway and DNS before changing anything

Do not assume the gateway. Run:

```bash
ip route
resolvectl status
ip -4 route show default
```

Record the address after `default via` as the gateway. In the example below, `192.168.0.1` is used because that is the gateway documented for the instructor's earlier HomeLab Portal LXC. **Use the actual gateway reported by this VM if it is different.**

Also confirm that the address you plan to use is not assigned to another device and is excluded from the router's DHCP pool or reserved for this VM. The current DHCP lease `192.168.0.108` is not automatically safe to hard-code just because it is assigned now. A DHCP reservation for this VM's MAC address (`bc:24:11:bf:89:df`) is often the simplest way to avoid conflicts. If you choose a manually configured address, coordinate it with the router's DHCP pool.

### 3A.3 Choose the static address

The requested static-address allocation range is `192.168.0.10` through `192.168.0.99`. Choose one unused address in this range for each VM. The example below assigns `192.168.0.10` to this VM. Before using it, confirm that it is not in use and that the router DHCP pool excludes it or has a reservation for this VM.

Example values, subject to the checks above:

| Setting | Example |
|---|---|
| Interface | `enp6s18` |
| Static IPv4 | `192.168.0.10/24` |
| Gateway | `192.168.0.1` (verify with `ip route`) |
| DNS | Gateway address and `1.1.1.1` |
| IPv4 DHCP | Disabled |

The address is inside `192.168.0.0/24`. Do not use `192.168.0.0` (network address) or `192.168.0.255` (broadcast address).

### 3A.4 Back up the current Netplan configuration

Keep the Proxmox console open while changing network settings. If you are connected only through SSH, a mistake can disconnect you.

```bash
sudo cp -a /etc/netplan/50-cloud-init.yaml /etc/netplan/50-cloud-init.yaml.bak
sudo ls -l /etc/netplan/
```

### 3A.5 Edit the existing file

Edit the current cloud-init Netplan file rather than creating a second file that configures the same interface:

```bash
sudo nano /etc/netplan/50-cloud-init.yaml
```

Replace its contents with the following example. Change the gateway if your `ip route` output reports a different one.

```yaml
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
```

Save in Nano with **Ctrl+O**, Enter, then **Ctrl+X**. YAML indentation matters: use spaces, not tabs.

If your real gateway is not `192.168.0.1`, replace it in both the `routes` and DNS sections with the correct router/DNS address. You may use other DNS resolvers approved for your network.

### 3A.6 Validate and test the change safely

First check the YAML and generated configuration:

```bash
sudo netplan generate
sudo netplan get
```

Then use Netplan's temporary test mode:

```bash
sudo netplan try
```

Netplan applies the candidate configuration temporarily and waits for confirmation. Verify that the connection still works before accepting the change. If connectivity is lost or the settings are wrong, do not confirm; let the timeout roll back. Keep the Proxmox console available as a recovery path.

If the test is successful, confirm it as prompted. If `netplan try` is unavailable or behaves unexpectedly, use the Proxmox console and carefully apply the configuration with:

```bash
sudo netplan apply
```

### 3A.7 Verify the static address and connectivity

```bash
ip -4 address show enp6s18
ip route
resolvectl status
ping -c 4 192.168.0.1
ping -c 4 1.1.1.1
ping -c 4 ubuntu.com
```

Expected:
- `enp6s18` shows `192.168.0.10/24` without the `dynamic` label.
- The default route points through the verified router gateway.
- DNS resolution works.
- The VM is reachable from another trusted LAN computer.

From another machine on the LAN, test:

```bash
ping 192.168.0.10
```

A failed ping alone does not prove the address is unreachable; ICMP may be blocked. Also test SSH or the required application port.

### 3A.8 Check cloud-init before turning this VM into a template

The file name `50-cloud-init.yaml` indicates that cloud-init may manage the network configuration. On a cloud-init image, it can regenerate Netplan files during boot or cloning. Check:

```bash
cloud-init status --long
sudo grep -R "network:" -n /etc/cloud/cloud.cfg /etc/cloud/cloud.cfg.d/ 2>/dev/null
sudo ls -l /etc/netplan/
```

If this VM is intended to be a **golden image/template**, decide how cloned VMs will receive their own addresses. Do not bake the same static address into a template that will be cloned multiple times; that creates duplicate-IP conflicts.

Recommended Proxmox template practice:
- Keep the template network on DHCP, or configure cloud-init networking to generate a unique address for each clone.
- Assign each clone a unique static IP using Proxmox Cloud-Init settings or a router DHCP reservation.
- Use a fixed address in the template only for a standalone VM that will not be cloned.
- After changing cloud-init network settings, test a full reboot and a test clone before using the template for students.

To disable cloud-init's network configuration, only do so when you have deliberately chosen to manage networking yourself. Create a file such as `/etc/cloud/cloud.cfg.d/99-disable-network-config.cfg` with:

```yaml
network:
  config: disabled
```

This prevents cloud-init from managing network configuration. It does not itself create a working static IP; Netplan must still contain the correct interface, address, route, and DNS configuration. Test this on a disposable clone first.

### 3A.9 Roll back if networking fails

From the Proxmox console, restore the backup:

```bash
sudo cp -a /etc/netplan/50-cloud-init.yaml.bak /etc/netplan/50-cloud-init.yaml
sudo netplan generate
sudo netplan apply
```

Then inspect:

```bash
ip -br address
ip route
```

If the backup file was not created, edit the YAML and restore the original DHCP configuration:

```yaml
network:
  version: 2
  ethernets:
    enp6s18:
      dhcp4: true
```

Apply using `sudo netplan apply`.

### 3A.10 Set and verify the hostname

Set the requested hostname:

```bash
sudo hostnamectl set-hostname white-board.local.com
```

Verify it:

```bash
hostname
hostnamectl
cat /etc/hostname
```

Expected static hostname:

```text
white-board.local.com
```

For local name resolution, inspect `/etc/hosts`:

```bash
sudo nano /etc/hosts
```

Keep the existing `127.0.0.1 localhost` entry and ensure there is a line for the machine hostname, for example:

```text
127.0.1.1 white-board.local.com white-board
```

Do not replace the localhost entry. Save the file and check:

```bash
getent hosts white-board.local.com
hostnamectl status
```

The `.local.com` suffix here is simply the hostname string configured on Linux; it does not automatically create public DNS or make the name resolvable by other computers. For LAN name resolution, configure the name in your router/local DNS, or add an appropriate hosts entry on clients.

**Golden-image warning:** if this VM will be cloned, do not leave every clone with the same hostname. Use a unique hostname for each clone (for example, `white-board-01.local.com`, `white-board-02.local.com`) after cloning, ideally through Proxmox Cloud-Init or a first-boot setup script. Likewise, assign each clone a unique IP address from the approved range.

### 3A.11 Student practice checklist

- [ ] Identify the interface using `ip -br address`.
- [ ] Identify the gateway using `ip route`.
- [ ] Read the existing Netplan YAML.
- [ ] Back up the original file.
- [ ] Configure a unique static IPv4 address from `192.168.0.10`–`192.168.0.99` and DNS.
- [ ] Set and verify the hostname with `hostnamectl`.
- [ ] Validate with `netplan generate`.
- [ ] Test with `netplan try` from a session with console access.
- [ ] Verify address, route, DNS, SSH, and LAN reachability.
- [ ] Explain why the same static IP must not be reused by multiple cloned VMs.

## 4. Update Ubuntu and install preparation tools

```bash
apt update
apt upgrade -y
apt install -y ca-certificates curl gnupg nano git vim net-tools
```

Check that Git and the basic tools are installed:

```bash
git --version
curl --version
```

## 5A. Set Docker group access for a trusted user (optional)

This step applies only if Docker Engine is installed directly on this Ubuntu machine. In the HomeLab Portal project, Docker runs inside the Ubuntu Proxmox CT; it does not change the separate `ubuntu24-golden-image` VM's network or power configuration.

To let the existing login user run Docker commands without `sudo`, use `usermod`:

```bash
DOCKER_USER="$(whoami)"
sudo usermod -aG docker "$DOCKER_USER"
```

Log out and log back in, or run `newgrp docker` in a new shell. Verify:

```bash
id
docker version
docker ps
docker compose version
```

Do not use `useradd -G docker` for an existing user: `useradd` creates a new account. Use `usermod -aG` to append an existing account to the group.

**Security:** the Docker group effectively grants root-level control of the machine. Use it only for a trusted administrator on a dedicated lab system. Keep `sudo docker ...` for ordinary student accounts and shared/production systems.

## 5. Install Docker Engine and Docker Compose

This is the package method actually used and tested in this Ubuntu 24.04 LXC. It installs Ubuntu's packaged Docker Engine and Compose v2 plugin.

```bash
apt update
apt install -y docker.io docker-compose-v2
```

Enable Docker at boot and start it now:

```bash
systemctl enable docker
systemctl start docker
```

Or use the equivalent one-line command:

```bash
systemctl enable --now docker
```

Verify the service and versions:

```bash
systemctl status docker --no-pager
systemctl is-enabled docker
systemctl is-active docker
docker --version
docker compose version
docker info
```

Expected checks:

- Docker service: active (running)
- Docker enabled: enabled
- Docker client and server respond
- Docker Compose v2 command works: `docker compose`

### 5.1 A note about the first installation attempt

Before Docker was installed, the following commands correctly reported that the service and command did not exist:

```text
Unit docker.service could not be found.
Command 'docker' not found
```

This was not a broken LXC. Docker had simply not been installed yet. Installing `docker.io` and `docker-compose-v2`, then enabling and starting the service, resolved it.

## 6. Test Docker with a temporary Nginx container

Before deploying our own application, test that Docker can pull and run a public image.

```bash
docker run -d \
  --name nginx-test \
  -p 8081:80 \
  nginx:latest
```

Check the container:

```bash
docker ps
```

Open this URL from a computer on the same LAN:

```text
http://192.168.0.6:8081
```

You should see the **Welcome to nginx!** page. This proves that Docker can download an image, create a container, and publish a host port.

Optional command-line test:

```bash
curl -I http://127.0.0.1:8081
```

Remove the temporary test container after confirming it works:

```bash
docker rm -f nginx-test
```

## 7. Download the student project from GitHub

The project lives inside the teacher's main student repository:

```text
AI-engineer-2-students/
└── homelab-portal/
```

On the LXC:

```bash
cd /opt
git clone https://github.com/bhaski-alagala/AI-engineer-2-students.git
cd /opt/AI-engineer-2-students/homelab-portal
```

Check the project files:

```bash
pwd
ls -la
```

The working directory should be:

```text
/opt/AI-engineer-2-students/homelab-portal
```

## 8. Create the local environment file

Copy the example file:

```bash
cp .env.example .env
nano .env
```

For a standalone student deployment with no Proxmox integration, leave the Proxmox settings blank and keep power actions disabled.

For the instructor's read-only Proxmox integration, use this structure and replace the placeholders locally:

```dotenv
PROXMOX_HOST=YOUR_PROXMOX_IP
PROXMOX_NODE=YOUR_NODE_NAME
PROXMOX_USER=portal-ro@pve
PROXMOX_TOKEN_NAME=portal
PROXMOX_TOKEN_SECRET=PASTE_NEW_TOKEN_SECRET_HERE
PROXMOX_VERIFY_SSL=false

ENABLE_PROXMOX_POWER_ACTIONS=false
PROXMOX_PORTAL_VMID=139
```

For this lab, the values are:

- Proxmox host: `192.168.0.3`
- Node: `ai`
- User: `portal-ro@pve`
- Token name: `portal`
- Portal CTID: `139`

**Do not put a real secret in this Markdown file, a screenshot, a terminal command, or GitHub.** Paste the token secret only into the private `.env` file on the LXC. The API token secret is shown by Proxmox only when it is created. If it was exposed, regenerate it and use the new value.

Save Nano with **Ctrl+O**, press **Enter**, then exit with **Ctrl+X**.

Check that Git is ignoring the local file:

```bash
git check-ignore .env
```

It should report `.env`. Never run `git add -f .env`.

### SSL verification setting

Use `PROXMOX_VERIFY_SSL=true` when Proxmox presents a certificate trusted by the LXC. The instructor lab used `false` because the private Proxmox server used its default/self-signed certificate. Disabling verification is a lab-only workaround; a trusted certificate is preferred.

## 9. Configure a dedicated read-only Proxmox API identity

Do not use `root` for the portal. Create a dedicated account and token.

### 9.1 Create the user

In Proxmox:

1. Select **Datacenter → Permissions → Users**.
2. Click **Add**.
3. Set username to `portal-ro`.
4. Select realm `Proxmox VE authentication server (pve)`.
5. Enable the account.
6. Add a comment such as `Read-only API account for HomeLab Portal`.
7. Click **Add**.

The user ID is:

```text
portal-ro@pve
```

### 9.2 Create the API token

1. Select **Datacenter → Permissions → API Tokens**.
2. Click **Add**.
3. Select user `portal-ro@pve`.
4. Set token ID/name to `portal`.
5. Keep **Privilege Separation** enabled.
6. Create the token.
7. Copy and securely store the secret immediately; Proxmox will not show it again.

The token ID is:

```text
portal-ro@pve!portal
```

In the portal's `.env`, the user and token name are separate fields:

```dotenv
PROXMOX_USER=portal-ro@pve
PROXMOX_TOKEN_NAME=portal
PROXMOX_TOKEN_SECRET=YOUR_PRIVATE_TOKEN_SECRET
```

### 9.3 Assign read-only permissions

Because privilege separation is enabled, assign the read-only role to both the user and the API token.

At **Datacenter → Permissions**, add:

| Path | Principal | Role | Propagate |
|---|---|---|---|
| `/` | `portal-ro@pve` | `PVEAuditor` | Yes |
| `/` | `portal-ro@pve!portal` | `PVEAuditor` | Yes |

Do not assign `PVEAdmin` or `Administrator` to this portal account/token. The read-only role is sufficient for the dashboard's status and inventory lookups.

The screenshots below show the user permission, token permission, and resulting permission list. The older environment screenshot is included only as a historical draft; use the dedicated `portal-ro@pve` identity shown in this guide, not the old root account line.

## 10. Validate the Compose configuration and launch the portal

From the project directory:

```bash
cd /opt/AI-engineer-2-students/homelab-portal
docker compose config
```

If the configuration is valid, build and start the application:

```bash
docker compose up -d --build
```

Check status:

```bash
docker compose ps
```

Follow logs:

```bash
docker compose logs -f
```

To return to the shell, press **Ctrl+C**. This stops log-following; it does not stop the application container.

Useful commands:

```bash
docker compose logs --tail=50
docker compose restart
docker compose stop
docker compose start
docker compose down
```

Open the portal from a browser:

```text
http://192.168.0.6:8080
```

## 11. Verify the application

### 11.1 Check the health endpoint

```bash
curl -i http://127.0.0.1:8080/health
```

The application should return HTTP 200.

### 11.2 Check the container

```bash
docker compose ps
docker compose logs --tail=50
```

The container should show as running and become healthy after its health check succeeds.

### 11.3 Check the browser dashboard

The final instructor screenshot shows:

- The AI Home Lab Control Center dashboard loads.
- The Proxmox integration warning is replaced by the student-safe status banner.
- The banner confirms live Proxmox status is available.
- Start/shutdown controls remain disabled.
- The registered Proxmox server entry appears in the inventory.

This confirms the app is reading Proxmox status while retaining the safe default for student use.

## 12. Understand student-safe mode

The default setting is:

```dotenv
ENABLE_PROXMOX_POWER_ACTIONS=false
```

This means the portal can display read-only Proxmox information, but its start/shutdown actions remain disabled.

Do not enable power actions for a shared student deployment. If an administrator later enables them for a controlled practical exercise, use a separate restricted account, test on disposable lab guests, and supervise the exercise. The read-only `PVEAuditor` account described above should remain read-only.

The portal's own container ID is set as:

```dotenv
PROXMOX_PORTAL_VMID=139
```

This allows the application to exclude its own CT from bulk power operations if those features are ever enabled.

## 13. Docker concepts demonstrated by this project

| Concept | Where students see it |
|---|---|
| Image | Built from the project's `Dockerfile` |
| Container | Running service named `homelab-portal` |
| Port mapping | Host port `8080` to container port `8080` |
| Environment variables | Local `.env` file |
| Named volume | `homelab_portal_data` stores SQLite data |
| Health check | Compose health status and `/health` endpoint |
| Logs | `docker compose logs` |
| Build | `docker compose up -d --build` |
| Service management | `docker compose stop/start/restart/down` |

### Database persistence

The database is stored in the named Docker volume `homelab_portal_data`. Recreating the application container does not normally delete this volume.

Inspect volumes:

```bash
docker volume ls
docker volume inspect homelab-portal_homelab_portal_data
```

**Warning:** `docker compose down -v` removes the Compose volume and deletes the saved SQLite data. Do not use it unless you intentionally want to reset the lab.

## 14. Troubleshooting

### Docker command not found

```bash
apt update
apt install -y docker.io docker-compose-v2
systemctl enable --now docker
```

### Docker service not running

```bash
systemctl status docker --no-pager
journalctl -u docker -n 100 --no-pager
systemctl restart docker
```

### Portal page does not open

```bash
docker compose ps
docker compose logs --tail=100
ss -lntp | grep 8080
curl -i http://127.0.0.1:8080/health
```

Check the CT IP, Proxmox firewall, LXC firewall, and whether another process is already using port 8080.

### Proxmox is not configured

Check that the `.env` file has the correct host, node, username, token name and token secret. Then recreate the app container:

```bash
docker compose up -d --force-recreate
docker compose logs --tail=100
```

Do not paste the token secret into chat, GitHub issues, or screenshots.

### Proxmox authentication or permission failure

- Confirm the user is `portal-ro@pve`.
- Confirm the token name is `portal`.
- Confirm the token secret matches the current token.
- Confirm `PVEAuditor` is assigned to both the user and token at path `/` with propagation enabled.
- Confirm the Proxmox node name is exactly `ai`.
- Check SSL verification settings and certificate trust.

### Browser shows favicon 404

A `GET /favicon.ico 404` log entry is normally just a missing browser icon. It does not mean the FastAPI application failed if the home page and health endpoint return successfully.

## 15. Command history from the verified installation

The following is a cleaned-up record of the commands used during this lab. It is organized for teaching; it omits repeated status checks and does not contain credentials.

```bash
# Identify the LXC
hostname
ip addr
ip route
free -h
df -h
cat /etc/os-release
uname -r

# Test network and prepare Ubuntu
ping -c 4 192.168.0.1
ping -c 4 8.8.8.8
ping -c 4 google.com
apt update
apt upgrade -y
apt install -y ca-certificates curl gnupg nano git vim net-tools

# Install and enable Docker
apt update
apt install -y docker.io docker-compose-v2
systemctl enable docker
systemctl start docker
systemctl status docker
docker --version
docker compose version
docker info

# Test Docker with Nginx
docker run -d --name nginx-test -p 8081:80 nginx:latest
docker ps
docker rm -f nginx-test

# Download and deploy the student project
cd /opt
git clone https://github.com/bhaski-alagala/AI-engineer-2-students.git
cd /opt/AI-engineer-2-students/homelab-portal
cp .env.example .env
nano .env
docker compose config
docker compose up -d --build
docker compose ps
docker compose logs -f

# Restart/rebuild after a configuration change
docker compose down
docker compose up -d --build
docker compose logs -f
```

## 16. Practical assessment for students

Ask students to demonstrate and explain each task:

- [ ] Explain the LXC CPU, RAM, swap, disk and network configuration.
- [ ] Explain why nesting is enabled for Docker inside LXC.
- [ ] Confirm Ubuntu release and network connectivity.
- [ ] Install Docker Engine and Compose.
- [ ] Explain the difference between Docker Engine and Docker Compose.
- [ ] Run the Nginx test container and open port 8081.
- [ ] Clone the teacher's GitHub repository.
- [ ] Explain why `.env` must not be committed.
- [ ] Build and start the portal with Compose.
- [ ] Read container logs and inspect health.
- [ ] Explain image, container, port mapping, environment variable and named volume.
- [ ] Explain why the Proxmox portal account uses `PVEAuditor`.
- [ ] Explain why student-safe mode is disabled for power operations.
- [ ] Demonstrate that the portal remains running after a container restart.

## 17. Screenshots from the instructor's verified lab

These screenshots are stored alongside this guide in `docs/images/`.

### 17.1 User permission — PVEAuditor

![Proxmox user permission assigned to portal-ro](./images/01-proxmox-user-role.webp)

### 17.2 API token permission — PVEAuditor

![Proxmox API token permission assigned to portal-ro token](./images/02-proxmox-api-token-role.webp)

### 17.3 Final Proxmox permission list

![Proxmox permissions list showing user and API token roles](./images/03-proxmox-permission-list.webp)

### 17.4 Final working HomeLab Portal dashboard

![Final HomeLab Portal dashboard with live Proxmox status and student-safe mode](./images/05-final-dashboard.webp)

An earlier `.env` screenshot was deliberately not published because it showed an outdated root-account setting. The current guide uses the dedicated `portal-ro@pve` read-only account instead.

## 18. Security and classroom deployment notes

- Keep the portal on a trusted private lab network.
- The current classroom app does not provide student login or role-based access control. Do not expose it directly to the public internet.
- Keep `ENABLE_PROXMOX_POWER_ACTIONS=false` for students.
- Use a dedicated least-privilege Proxmox API identity; never use a root token for this application.
- Keep `.env` private and out of Git.
- Regenerate a token immediately if its secret is exposed.
- Before changing the repository from public to private, review all committed files and screenshots for credentials, personal data, and internal details.
- When the repository becomes private, invite students by their GitHub usernames or the email addresses associated with their GitHub accounts. A Gmail address by itself does not grant repository access.

---

**Prepared by Bhaskar — Bhaskar's Home Lab Setup — 2026**

