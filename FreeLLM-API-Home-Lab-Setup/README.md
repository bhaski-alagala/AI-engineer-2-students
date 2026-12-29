# FreeLLM API — Proxmox Home Lab Setup

**Prepared by Bhaskar · 2026**

This practical project documents how to deploy [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) on a dedicated Ubuntu Server VM in Proxmox, connect provider APIs and a local Gemma4 endpoint, and configure supported desktop clients.

> **Important:** FreeLLMAPI is a gateway/router. It does not make paid provider models free and does not supply provider API credits. You must comply with each provider's terms, rate limits and free-tier rules. Model aliases such as `claude-sonnet-*` are routing labels in this gateway; they do **not** mean that Anthropic Claude models are being run for free.

## Lab topology

| Component | Example value | Notes |
|---|---|---|
| Hypervisor | Proxmox VE | Create a dedicated VM |
| Gateway VM | Ubuntu Server 24.04 LTS | 2 vCPU, 4 GB RAM, 32 GB disk |
| Gateway hostname | `freellmapi` | Change if already used |
| Gateway address | `192.168.0.7` | Example static LAN address |
| Gateway web/API port | `3001` | Restrict to trusted LAN |
| Local Gemma4 host | `192.168.0.4` | Existing lab endpoint |
| Gemma4 API | `http://192.168.0.4:8336/v1` | Verify on your server |
| Gemma4 model | `gemma4-e4b` | Verify actual model ID |

**IP planning:** The values above are examples from the lab plan. Before using them, confirm that the addresses are unused and reserved in your router. The gateway's default route/gateway is not assumed: check your actual router address with `ip route`.

## Contents

1. [Architecture and prerequisites](#1-architecture-and-prerequisites)
2. [Create the Proxmox VM](#2-create-the-proxmox-vm)
3. [Configure Ubuntu networking](#3-configure-ubuntu-networking)
4. [Install Docker Compose](#4-install-docker-compose)
5. [Deploy FreeLLMAPI](#5-deploy-freellmapi)
6. [First login and gateway key](#6-first-login-and-gateway-key)
7. [Configure cloud providers](#7-configure-cloud-providers)
8. [Connect the local Gemma4 API](#8-connect-the-local-gemma4-api)
9. [Configure Claude Desktop](#9-configure-claude-desktop)
10. [Optional: ChatGPT desktop / Codex-compatible client](#10-optional-chatgpt-desktop--codex-compatible-client)
11. [Verify, troubleshoot and maintain](#11-verify-troubleshoot-and-maintain)
12. [Student practical exercises](#12-student-practical-exercises)
13. [Security checklist](#13-security-checklist)

---

## 1. Architecture and prerequisites

### Request flow

```text
Claude Desktop / compatible client
             |
             | Gateway URL + unified gateway key
             v
     FreeLLMAPI on Ubuntu VM
       192.168.0.7:3001
             |
       Provider routing
        /           \
       v             v
Cloud model APIs   Local Gemma4
                   192.168.0.4:8336
```

### Requirements

- A Proxmox VE host and access to create/start a VM.
- Ubuntu Server 24.04 LTS ISO.
- A LAN address reserved for the gateway VM.
- Docker Engine and Docker Compose v2.
- Provider accounts and API keys for whichever cloud providers you choose.
- Existing Gemma4 OpenAI-compatible endpoint, only if using the local model.
- A desktop computer on the same trusted LAN for the client setup.

### Official references

- FreeLLMAPI project: https://github.com/tashfeenahmed/freellmapi
- Installation guide: https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/install/01-install.md
- Agent/desktop clients guide: https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/clients/01-agent-clients.md
- Docker Engine for Ubuntu: https://docs.docker.com/engine/install/ubuntu/

The upstream project documentation is authoritative for current options and commands. Re-check it before upgrading because configuration and client support can change.

## 2. Create the Proxmox VM

Create a dedicated VM in the Proxmox web interface.

| Setting | Suggested value |
|---|---|
| Name | `freellmapi` |
| OS | Ubuntu Server 24.04 LTS |
| CPU | 2 cores |
| Memory | 4096 MB |
| Disk | 32 GB (or more if required) |
| SCSI controller | VirtIO SCSI |
| Network | VirtIO, bridge `vmbr0` |
| Boot | Ubuntu Server ISO |

1. Upload the Ubuntu Server ISO to Proxmox storage.
2. Create the VM using the values above.
3. Attach the ISO and install Ubuntu Server.
4. Create a named administrative account.
5. Enable OpenSSH Server during installation if you want remote administration.
6. Complete installation, reboot and remove/detach the ISO.
7. Log in through the Proxmox console or SSH.

Do not install this gateway into the Proxmox host itself. Keep it isolated in its own guest VM.

## 3. Configure Ubuntu networking

### 3.1 Identify the interface and current network

Run inside the Ubuntu VM:

```bash
ip -br addr
ip route
```

Record the interface name (for example, `ens18`), current address, and default gateway. Do not blindly assume the interface or router address.

### 3.2 Find the Netplan file

```bash
ls -l /etc/netplan/
sudo netplan get
```

Back up the current configuration:

```bash
sudo cp -a /etc/netplan /etc/netplan.backup
```

Edit the existing YAML file. Example only — replace `ens18`, address, gateway and DNS with values appropriate to your network:

```bash
sudo nano /etc/netplan/00-installer-config.yaml
```

Example static address configuration:

```yaml
network:
  version: 2
  ethernets:
    ens18:
      dhcp4: false
      addresses:
        - 192.168.0.7/24
      routes:
        - to: default
          via: 192.168.0.1
      nameservers:
        addresses:
          - 192.168.0.1
          - 1.1.1.1
```

In this example, `192.168.0.1` is a placeholder gateway/DNS address. Use the actual gateway reported by `ip route` and DNS servers approved for your LAN. Ensure the selected static address is outside the DHCP pool or reserved in the router.

Validate and apply:

```bash
sudo netplan generate
sudo netplan try
```

Confirm connectivity when prompted. If everything works:

```bash
sudo netplan apply
ip -br addr
ip route
ping -c 4 192.168.0.1
ping -c 4 1.1.1.1
getent hosts github.com
```

Replace the ping gateway address with your real gateway. If remotely connected, use `netplan try` carefully so an incorrect config can roll back.

Set the hostname:

```bash
sudo hostnamectl set-hostname freellmapi
hostnamectl
```

## 4. Install Docker Compose

Update Ubuntu and install basic tools:

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y ca-certificates curl wget git nano openssl ufw jq
```

Install Ubuntu's packaged Docker Engine and Compose v2 plugin:

```bash
sudo apt install -y docker.io docker-compose-v2
sudo systemctl enable --now docker
sudo systemctl status docker --no-pager
```

Verify:

```bash
sudo docker --version
sudo docker compose version
sudo docker run --rm hello-world
```

Use `sudo` with Docker commands unless you have deliberately configured Docker group access. Membership in the Docker group grants highly privileged access to the host.

### Why does Docker show “permission denied”?

If you run:

```bash
id
docker ps
```

and your groups do not include `docker`, the current Linux user cannot access `/var/run/docker.sock`. This is expected on a standard Ubuntu Docker installation. It does not mean Docker is broken.

**Option 1 — Use sudo (recommended for this student guide):**

Run Docker commands with `sudo`, for example:

```bash
sudo docker ps
sudo docker compose ps
sudo docker compose logs --tail=100 freellmapi
```

All Docker commands in the remaining steps of this guide use `sudo`. Do not add `sudo` to ordinary commands such as `cd`, `nano` or `ip`.

**Option 2 — Allow your user to run Docker without sudo (optional):**

Only do this on a trusted lab VM when you understand the security impact. The Docker group grants root-equivalent control of the host.

```bash
sudo usermod -aG docker "$USER"
```

Then completely log out of the Ubuntu session and log back in (or reboot). Verify the new group membership:

```bash
id
docker ps
```

You should see `docker` in the group list. If it is not present, do not assume the change worked; log out/in again and check `getent group docker`. Until group membership is active, continue using `sudo docker ...`.

For classroom systems, prefer Option 1 unless the instructor intentionally wants students to learn Docker group permissions.

## 5. Deploy FreeLLMAPI

### 5.1 Create the application directory

```bash
sudo mkdir -p /opt/freellmapi
sudo chown "$USER":"$USER" /opt/freellmapi
cd /opt/freellmapi
git clone https://github.com/tashfeenahmed/freellmapi.git .
```

Review the upstream Compose file and instructions before running:

```bash
less docker-compose.yml
```

If the upstream repository changes its Compose filename or deployment method, follow its current installation guide.

### 5.2 Create the environment file

Generate a unique encryption key on the VM:

```bash
cd /opt/freellmapi
ENCRYPTION_KEY="$(openssl rand -hex 32)"
printf 'ENCRYPTION_KEY=%s\nPORT=3001\n' "$ENCRYPTION_KEY" > .env
chmod 600 .env
```

**Never paste the encryption key into GitHub, chat, screenshots, class notes or a shared terminal.** Keep a secure backup of this key. Losing it may prevent the application from decrypting stored secrets.

### 5.3 Start the gateway for LAN access

The upstream documentation shows the Compose service bound to localhost by default. To make it reachable from other trusted LAN devices, use the documented host-bind option:

```bash
cd /opt/freellmapi
sudo HOST_BIND=0.0.0.0 sudo docker compose up -d
```

**Important when using sudo:** Do not write `sudo HOST_BIND=0.0.0.0 sudo docker compose ...`. That does not reliably pass the variable to Compose. Use the exact `sudo env HOST_BIND=0.0.0.0 docker compose up -d` command above. Verify the published address:

```bash
sudo docker compose ps
```

The PORTS column should show `0.0.0.0:3001->3001/tcp` (or an equivalent wildcard IPv6 binding). If it still shows `127.0.0.1:3001->3001/tcp`, inspect the resolved Compose configuration with:

```bash
sudo env HOST_BIND=0.0.0.0 docker compose config
```

Check service state and logs:

```bash
sudo docker compose ps
sudo docker compose logs --tail=100 freellmapi
```

Follow logs while diagnosing:

```bash
sudo docker compose logs -f freellmapi
```

The dashboard should be reachable from a LAN browser at:

```text
http://192.168.0.7:3001
```

Replace the address with the real VM address if different. Do not expose this HTTP endpoint directly to the public internet.

### 5.4 First-run setup code

The first account registration may require a one-time setup code printed in the application logs. Inspect the logs:

```bash
sudo docker compose logs freellmapi
```

Look for the first-run setup code message. Enter the code in the registration flow and create the administrator account. Do not include the code in screenshots or public documentation.

## 6. First login and gateway key

1. Open `http://192.168.0.7:3001` from a trusted LAN browser.
2. Complete the first-run registration using the code from the VM logs.
3. Sign in to the dashboard.
4. Locate the gateway/unified API key section (the menu label can vary by version).
5. Create a gateway key for your client.
6. Copy it directly into your local client configuration.
7. Store it in a password manager or other approved secret store.

The gateway key is not the same as the upstream provider API keys. Do not publish either type of key.

## 7. Configure cloud providers

FreeLLMAPI routes requests to provider accounts that you configure. Add only providers for which you have an account and permission to use the API.

General workflow:

1. Open the gateway dashboard.
2. Click **Keys** in the top navigation bar. This is where gateway API keys and provider credentials are managed; the exact page layout can vary by version.
3. Distinguish the two key types:
   - **Gateway/unified API key:** Used by your desktop client to authenticate to FreeLLMAPI.
   - **Provider API key:** A credential from a cloud provider, entered only when you want to use your own provider account.
4. To create a gateway key, use the gateway-key section on the Keys page and create a key for your client. Copy it once and store it securely.
5. To add a provider credential, use the provider section on the Keys page, select the provider and enter its API key from the provider's official console.
6. Save and use the dashboard's connection/test function if available.
7. Add or enable the model IDs supported by that provider.
8. Configure routing/model aliases for the clients you use.

**Do not confuse enabled models with API keys.** The Models page can show many enabled models, including no-key/shared provider routes. An enabled model does not mean you have a separate personal API key for that model, nor does it guarantee unlimited access. Shared no-key routes may have quotas, rate limits or availability restrictions.

Examples of provider services that may offer free tiers or trial quotas at certain times include Google AI Studio/Gemini, Groq, Cerebras, Mistral and OpenRouter. Availability, eligibility, model lists, quotas and pricing change. Check each provider's current terms and pricing directly; do not assume a permanent free tier.

### Suggested classroom routing policy

| Gateway alias / client role | Suggested route | Reason |
|---|---|---|
| Fast / Haiku-style alias | A fast, low-latency provider model | Quick connectivity checks and short tasks |
| Balanced / Sonnet-style alias | A capable general-purpose model | Daily coding and explanations |
| Strong / Opus-style alias | A strongest available permitted model | More demanding reasoning |

These are routing labels, not a promise that the named Anthropic models are available. Select actual provider model IDs in the gateway's mapping screen. The exact UI may change by FreeLLMAPI version.

## 8. Connect the local Gemma4 API

This section uses the existing lab endpoint from the setup plan:

- Gemma4 host: `192.168.0.4`
- API base URL: `http://192.168.0.4:8336/v1`
- Expected model label: `gemma4-e4b`

Confirm the address and port on the Gemma4 host first. The API must listen on a LAN-reachable interface, and a firewall must permit traffic from the gateway VM.

### 8.1 Test from the FreeLLMAPI VM

```bash
ping -c 4 192.168.0.4
curl -i http://192.168.0.4:8336/v1/models
```

If the service requires authentication, use the documented authorization header with your locally stored token. Do not put that token in this repository or paste it into a public terminal capture.

Inspect the models response and confirm the exact model ID. Do not assume the configured model name matches the server's advertised ID.

### 8.2 Optional: test from inside the gateway container

```bash
cd /opt/freellmapi
sudo docker compose exec freellmapi node -e "fetch('http://192.168.0.4:8336/v1/models').then(async r=>console.log(r.status,await r.text())).catch(console.error)"
```

If `host` networking or container DNS differs in your deployment, use the actual reachable LAN address. A successful models request confirms network reachability and the models endpoint only; it does not yet prove that chat completions, streaming or tool calls work.

### 8.3 Add Gemma4 as a custom provider

Use the FreeLLMAPI dashboard's custom-provider configuration. The expected OpenAI-compatible base URL is:

```text
http://192.168.0.4:8336/v1
```

Use the exact model ID returned by `/v1/models`. If the interface asks whether the model supports tool calls, start with tools disabled unless you have tested Gemma4's tool-call behavior.

The project's declarative configuration documentation describes a `customProviders` structure. This example is illustrative; use the exact configuration file location and schema documented by the installed FreeLLMAPI version:

```json
{
  "customProviders": [
    {
      "baseUrl": "http://192.168.0.4:8336/v1",
      "label": "Gemma4 Local",
      "models": [
        {
          "model": "gemma4-e4b",
          "displayName": "Gemma4 E4B Local",
          "supportsTools": false
        }
      ]
    }
  ]
}
```

Do not assume the example is a complete replacement for an existing config file. Merge the provider entry into the supported configuration using the current upstream schema.

Test a simple chat completion through the gateway, then test streaming separately. If the model is too slow for a client connectivity check, map the quick-check alias to a faster provider model rather than concluding the gateway is broken.

## 9. Configure Claude Desktop

The FreeLLMAPI client guide describes a Claude Desktop third-party Gateway setup.

On the desktop computer:

1. Open Claude Desktop.
2. Open **Setup** and then **Gateway** (labels may vary by app version).
3. Enter the FreeLLMAPI server origin as the base URL:

   ```text
   http://192.168.0.7:3001
   ```

   Use the bare origin here; do not append `/v1`. The Claude Desktop Gateway integration appends its own API paths.
4. Enter the FreeLLMAPI unified gateway key in the API-key field (sent as `x-api-key` by this integration).
5. Select **Check again** / test the connection.
6. Choose a configured model alias and send a short test prompt.
7. Inspect the FreeLLMAPI logs to verify that the request reached the expected provider.

**Important model naming note:** aliases such as `claude-haiku-*`, `claude-sonnet-*` and `claude-opus-*` can be used by the gateway as names for mapped routes. They are not proof of Anthropic model inference. The gateway routes each alias to the provider/model you configured.

If the connection check times out, use a fast model for the quick check, verify the gateway key and URL, and inspect server logs.

## 10. Optional: ChatGPT desktop / Codex-compatible client

The upstream client guide describes a Codex-compatible setup command. It updates the Codex configuration used by supported Codex/ChatGPT desktop coding experiences; it does **not** replace the native ChatGPT model picker or bypass a ChatGPT subscription.

From a terminal on the desktop where Node.js/npm are available, follow the exact current upstream command. The documented form is:

```bash
npx freellmapi setup-codex \
  --url http://192.168.0.7:3001 \
  --api-key YOUR_UNIFIED_GATEWAY_KEY
```

Replace the placeholder with the gateway key locally. Do not commit the real value or put it in a shared shell history. The OpenAI-compatible API base URL used by compatible clients is:

```text
http://192.168.0.7:3001/v1
```

The helper may modify your local Codex configuration. Review the upstream instructions and back up your existing config first. The upstream guide documents an undo option:

```bash
npx freellmapi setup-codex --undo
```

Do this only if you want to revert the helper's changes. Confirm the exact syntax in the current upstream guide before executing.

## 11. Verify, troubleshoot and maintain

### 11.1 Verification checklist

Run on the Ubuntu gateway VM:

```bash
hostnamectl
ip -br addr
ip route
sudo docker --version
sudo docker compose version
cd /opt/freellmapi
sudo docker compose ps
curl -I http://127.0.0.1:3001
```

Run from another trusted LAN computer:

```bash
curl -I http://192.168.0.7:3001
```

Then verify in the dashboard:
- Administrator sign-in works.
- A gateway key was created.
- At least one provider/model is configured.
- A short request completes.
- Gateway logs show the request and selected route.
- Gemma4 works, if configured.

### 11.2 Common problems

| Symptom | Checks |
|---|---|
| Browser cannot open gateway | Confirm VM IP, `sudo docker compose ps`, listening port and firewall |
| Container exits/restarts | Run `sudo docker compose logs --tail=200 freellmapi` |
| Port only works inside VM | Confirm Compose host binding is set to LAN mode and check network/firewall |
| Claude Desktop cannot connect | Use origin URL without `/v1`, verify key, check gateway logs |
| Model test times out | Map the test alias to a faster model; check provider quota and logs |
| Provider authentication fails | Re-enter provider key locally and check provider account status |
| Gemma4 models endpoint fails | Check Gemma4 service, bind address, port, routing and host firewall |
| Gemma4 is listed but chat fails | Verify exact model ID and OpenAI-compatible chat endpoint behavior |
| Tool calls fail | Disable tool support for that local model until tested |

Useful commands:

```bash
cd /opt/freellmapi
sudo docker compose ps
sudo docker compose logs --tail=200 freellmapi
sudo docker compose restart freellmapi
sudo ss -lntp | grep 3001
sudo ufw status verbose
```

### 11.3 Firewall

A basic UFW policy for SSH and the gateway port on a trusted private LAN:

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow from 192.168.0.0/24 to any port 22 proto tcp
sudo ufw allow from 192.168.0.0/24 to any port 3001 proto tcp
sudo ufw enable
sudo ufw status verbose
```

Change the subnet to the actual LAN subnet. If you are connected remotely over SSH, add the correct SSH allow rule before enabling UFW to avoid locking yourself out.

**Docker warning:** Docker-published ports may bypass ordinary UFW filtering depending on the rules and Docker networking configuration. Do not rely on UFW alone as proof that a published container port is restricted. For stronger isolation, bind to a trusted interface, apply Docker-aware filtering (for example, the `DOCKER-USER` chain), and test access from an untrusted network. Do not configure router port forwarding for this lab service.

### 11.4 Update

Review upstream release notes and backup first. Then, from the application directory:

```bash
cd /opt/freellmapi
sudo docker compose pull
sudo docker compose up -d
sudo docker compose ps
sudo docker compose logs --tail=100 freellmapi
```

Do not blindly update production/student systems during a class. Test updates in a snapshot or a separate VM first.

### 11.5 Back up application data and encryption key

The upstream Compose deployment uses persistent storage for application data. Confirm the actual Docker volume name before backing it up:

```bash
cd /opt/freellmapi
docker volume ls
sudo docker compose config
```

The following example assumes the volume is named `freellmapi-data`. Confirm the actual name in your deployment before running:

```bash
mkdir -p "$HOME/freellmapi-backups"
cd /opt/freellmapi
sudo docker compose stop freellmapi
docker run --rm \
  -v freellmapi-data:/data:ro \
  -v "$HOME/freellmapi-backups":/backup \
  alpine tar czf "/backup/freellmapi-$(date +%F).tar.gz" -C /data .
sudo docker compose start freellmapi
```

Securely back up `.env` separately using encrypted storage and restrictive permissions. The backup is incomplete without the original encryption key. Never upload backup archives or `.env` to this public repository.

## 12. Student practical exercises

Complete the tasks in order and record results without recording secrets.

### Exercise 1 — Proxmox and Ubuntu

- [ ] Create a dedicated Ubuntu Server VM.
- [ ] Configure CPU, memory, disk and VirtIO networking.
- [ ] Identify the guest network interface.
- [ ] Set a static address and verify the default route.
- [ ] Confirm LAN and internet connectivity.

### Exercise 2 — Docker

- [ ] Install Docker Engine and Compose v2.
- [ ] Enable Docker at boot.
- [ ] Run `hello-world`.
- [ ] Explain the difference between an image, a container, a volume and a Compose service.

### Exercise 3 — FreeLLMAPI deployment

- [ ] Clone the upstream repository.
- [ ] Generate a unique encryption key.
- [ ] Create a protected `.env`.
- [ ] Start the Compose stack.
- [ ] Read logs and complete first-run registration.
- [ ] Explain why the gateway port should not be exposed to the public internet.

### Exercise 4 — Providers and routing

- [ ] Add one provider using your own permitted API account.
- [ ] Configure a model route.
- [ ] Generate a gateway key.
- [ ] Test a short prompt.
- [ ] Inspect logs and explain the request path.

### Exercise 5 — Local model

- [ ] Test reachability to the Gemma4 host.
- [ ] Retrieve the model list.
- [ ] Add the correct model ID as a custom provider.
- [ ] Test a chat request.
- [ ] Explain why models-list success does not guarantee tool-call compatibility.

### Exercise 6 — Desktop client and operations

- [ ] Configure Claude Desktop Gateway.
- [ ] Test the selected route.
- [ ] Review gateway logs.
- [ ] Test firewall access from a second LAN device.
- [ ] Perform a backup and explain what must be protected.

### Submission checklist

Students should submit:
- A diagram of their VM and request flow.
- Sanitized output of `ip -br addr`, `sudo docker compose ps` and `sudo docker compose version`.
- Screenshots of the dashboard and client connection with keys/tokens hidden.
- A short explanation of provider routing and local Gemma4.
- A troubleshooting note for one issue they solved.

## 13. Security checklist

- [ ] Never commit `.env`, API keys, gateway keys, setup codes, passwords or backups.
- [ ] Keep `.env` permissions restrictive (`chmod 600 .env`).
- [ ] Back up the encryption key securely.
- [ ] Do not expose port 3001 to the public internet.
- [ ] Restrict access to the trusted LAN or a private VPN.
- [ ] Keep Ubuntu and the Docker images updated after testing.
- [ ] Use separate gateway keys for different students/clients where supported.
- [ ] Revoke keys that are lost or no longer needed.
- [ ] Use provider accounts and quotas responsibly.
- [ ] Redact personal information and secrets from screenshots and logs.

---

## Lab reference screenshot

The screenshot below is the repository overview image supplied when this guide was prepared. It is included as a documentation reference, not as a screenshot of the running FreeLLMAPI application.

![AI Engineer 2 student repository overview](./images/repository-overview.jpg)

---

**Prepared by Bhaskar · 2026**  
**Bhaskar's Home Lab Setup — Student Practical Guide**
