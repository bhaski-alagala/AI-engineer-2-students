
# Home Lab Tools

Useful tools you can self-host on a Proxmox home lab. You do **not** need all of them: pick what your current lesson needs.

**Run with:** LXC = Proxmox container, VM = virtual machine, K8s = Kubernetes, CLI = command-line tool.

## Suggested VM layout

Sizes are rough starting points. Increase them as you add tools.

| VM | Purpose | vCPU / RAM / disk | Tools |
|---|---|---|---|
| core (LXC) | DNS and proxy | 1 / 1 GB / 10 GB | Pi-hole, Nginx Proxy Manager |
| docker | Everyday apps | 4 / 8 GB / 80 GB | Portainer, Gitea, Homepage, Uptime Kuma |
| monitor | Observability | 2 / 4 GB / 50 GB | Prometheus, Grafana, Loki |
| ai | Local models | 6 / 16 GB / 100 GB | Ollama, Open WebUI, Qdrant |
| k3s (3 VMs) | Kubernetes practice | 2 / 4 GB / 40 GB each | K3s, Argo CD, Longhorn |

This layout needs about 41 GB of RAM plus some for Proxmox itself. With 16 GB, start with `core` and `docker`, and try one small model at a time.

## Learning path

1. Pi-hole, Docker, Portainer
2. Nginx Proxy Manager, Gitea, Homepage
3. Prometheus, Grafana, Uptime Kuma
4. Ollama, Open WebUI, Qdrant
5. K3s, Helm, Argo CD


## 1. Virtualization, backup and provisioning

| Tool | What it does | Run with |
|---|---|---|
| [Proxmox Backup Server](https://github.com/proxmox/proxmox-backup) | Deduplicated VM and container backups (install guide in Proxmox docs) | VM or bare metal |
| [Proxmox VE Helper-Scripts](https://github.com/community-scripts/ProxmoxVE) | One-line installers for many tools here; read a script before running it | Proxmox host |
| [OpenTofu](https://github.com/opentofu/opentofu) | Create VMs from code | CLI |
| [Ansible](https://github.com/ansible/ansible) | Configure many servers at once | CLI |
| [Packer](https://github.com/hashicorp/packer) | Build VM templates | CLI |

## 2. Network, DNS and remote access

| Tool | What it does | Run with |
|---|---|---|
| [Pi-hole](https://github.com/pi-hole/pi-hole) | Local DNS and ad blocking | LXC, Docker |
| [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome) | Alternative to Pi-hole | LXC, Docker |
| [Technitium DNS](https://github.com/TechnitiumSoftware/DnsServer) | Full DNS server with your own zones | LXC, Docker |
| [OPNsense](https://github.com/opnsense/core) | Firewall, router, VLANs | VM |
| [Nginx Proxy Manager](https://github.com/NginxProxyManager/nginx-proxy-manager) | Friendly names and HTTPS through a web UI | Docker |
| [Traefik](https://github.com/traefik/traefik) | Reverse proxy and Kubernetes ingress | Docker, K8s |
| [Caddy](https://github.com/caddyserver/caddy) | Simple web server with automatic HTTPS | LXC, Docker |
| [Headscale](https://github.com/juanfont/headscale) | Self-hosted Tailscale control server | LXC, Docker |
| [WireGuard Easy](https://github.com/wg-easy/wg-easy) | VPN into your lab | Docker |
| [NetBox](https://github.com/netbox-community/netbox) | Record IP addresses and devices | Docker |

## 3. Containers and Kubernetes

| Tool | What it does | Run with |
|---|---|---|
| [Docker Engine](https://github.com/moby/moby) | Run containers | VM |
| [Portainer CE](https://github.com/portainer/portainer) | Web UI for Docker and Kubernetes | Docker, K8s |
| [Dockge](https://github.com/louislam/dockge) | Manage Compose stacks | Docker |
| [K3s](https://github.com/k3s-io/k3s) | Lightweight Kubernetes; start here | VMs |
| [Talos Linux](https://github.com/siderolabs/talos) | Locked-down OS made for Kubernetes | VMs |
| [Helm](https://github.com/helm/helm) | Kubernetes package manager | CLI |
| [Headlamp](https://github.com/kubernetes-sigs/headlamp) | Kubernetes web UI | Desktop, K8s |
| [k9s](https://github.com/derailed/k9s) | Kubernetes terminal UI | CLI |
| [MetalLB](https://github.com/metallb/metallb) | LoadBalancer IPs on a home network | K8s |
| [cert-manager](https://github.com/cert-manager/cert-manager) | Automatic TLS certificates | K8s |
| [Longhorn](https://github.com/longhorn/longhorn) | Replicated storage across nodes | K8s |

## 4. Git, CI/CD and registry (your local GitHub)

| Tool | What it does | Run with |
|---|---|---|
| [Gitea](https://github.com/go-gitea/gitea) | Lightweight local GitHub | LXC, Docker |
| [Forgejo](https://forgejo.org) | Community-run fork of Gitea | LXC, Docker |
| [GitLab CE](https://github.com/gitlabhq/gitlabhq) | Full DevOps platform; needs more RAM | VM |
| [Jenkins](https://github.com/jenkinsci/jenkins) | Classic CI/CD server | Docker |
| [Woodpecker CI](https://github.com/woodpecker-ci/woodpecker) | Lightweight pipelines for Gitea/Forgejo | Docker |
| [Argo CD](https://github.com/argoproj/argo-cd) | GitOps deployment | K8s |
| [Harbor](https://github.com/goharbor/harbor) | Private image registry with scanning | VM, K8s |
| [SonarQube](https://github.com/SonarSource/sonarqube) | Code quality checks | Docker |

## 5. Monitoring and logging

| Tool | What it does | Run with |
|---|---|---|
| [Prometheus](https://github.com/prometheus/prometheus) | Collects metrics | Docker, K8s |
| [Grafana](https://github.com/grafana/grafana) | Dashboards | LXC, Docker |
| [Node Exporter](https://github.com/prometheus/node_exporter) | Linux host metrics | Direct install |
| [cAdvisor](https://github.com/google/cadvisor) | Container metrics | Docker |
| [Alertmanager](https://github.com/prometheus/alertmanager) | Sends alerts | Docker, K8s |
| [Loki](https://github.com/grafana/loki) | Stores logs | Docker, K8s |
| [Grafana Alloy](https://github.com/grafana/alloy) | Ships logs and metrics (use instead of Promtail) | Direct, Docker |
| [Uptime Kuma](https://github.com/louislam/uptime-kuma) | Is my service up? | LXC, Docker |
| [Netdata](https://github.com/netdata/netdata) | Instant live server graphs | Direct, Docker |
| [Zabbix](https://github.com/zabbix/zabbix) | Server and network monitoring | VM |
| [OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector) | Receives traces, metrics and logs | Docker, K8s |
| [Jaeger](https://github.com/jaegertracing/jaeger) | View request traces | Docker, K8s |

## 6. Local AI (for AI engineers)

| Tool | What it does | Run with |
|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | Run LLMs locally | VM, Docker |
| [Open WebUI](https://github.com/open-webui/open-webui) | Chat UI for Ollama; keep it updated | Docker |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Efficient CPU and GPU inference | Direct, Docker |
| [vLLM](https://github.com/vllm-project/vllm) | Fast model serving; best with a GPU | Docker, K8s |
| [LocalAI](https://github.com/mudler/LocalAI) | OpenAI-compatible local API | Docker |
| [LiteLLM](https://github.com/BerriAI/litellm) | One API gateway for many models | Docker |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | Chat with your documents | Docker |
| [Dify](https://github.com/langgenius/dify) | Build AI apps visually | Docker |
| [Langflow](https://github.com/langflow-ai/langflow) | Visual agent and RAG builder | Docker |
| [n8n](https://github.com/n8n-io/n8n) | Workflow automation; keep it updated | Docker |
| [Qdrant](https://github.com/qdrant/qdrant) | Vector database | Docker |
| [Chroma](https://github.com/chroma-core/chroma) | Simple vector database | Docker |
| [Langfuse](https://github.com/langfuse/langfuse) | Trace and evaluate LLM apps | Docker |
| [MLflow](https://github.com/mlflow/mlflow) | Track experiments and models | Docker |
| [JupyterLab](https://github.com/jupyterlab/jupyterlab) | Notebooks | VM, Docker |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Image generation; GPU advised | VM |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Speech to text | Direct, Docker |
| [SearXNG](https://github.com/searxng/searxng) | Private search, useful for agents | Docker |

## 7. Databases, queues and storage

| Tool | What it does | Run with |
|---|---|---|
| [PostgreSQL](https://github.com/postgres/postgres) | Main SQL database | LXC, Docker |
| [pgvector](https://github.com/pgvector/pgvector) | Vector search inside PostgreSQL | Extension |
| [MariaDB](https://github.com/MariaDB/server) | MySQL-compatible database | LXC, Docker |
| [Valkey](https://github.com/valkey-io/valkey) | Cache, open Redis fork | LXC, Docker |
| [MongoDB](https://github.com/mongodb/mongo) | Document database | Docker |
| [RabbitMQ](https://github.com/rabbitmq/rabbitmq-server) | Message queue | Docker |
| [Apache Kafka](https://github.com/apache/kafka) | Event streaming | VM, Docker |
| [Adminer](https://github.com/vrana/adminer) | Database web UI | Docker |
| [SeaweedFS](https://github.com/seaweedfs/seaweedfs) | S3-style object storage | Docker, K8s |
| [TrueNAS](https://github.com/truenas/middleware) | Network storage (NAS) | VM with passed-through disks |
| [OpenMediaVault](https://github.com/openmediavault/openmediavault) | Lighter NAS | VM |
| [Nextcloud](https://github.com/nextcloud/server) | Your own file cloud | VM, Docker |

## 8. Security and identity

| Tool | What it does | Run with |
|---|---|---|
| [Vaultwarden](https://github.com/dani-garcia/vaultwarden) | Password manager (Bitwarden-compatible) | Docker |
| [Authentik](https://github.com/goauthentik/authentik) | Single sign-on | Docker, K8s |
| [Keycloak](https://github.com/keycloak/keycloak) | Enterprise identity server | Docker, K8s |
| [OpenBao](https://github.com/openbao/openbao) | Secrets management, open Vault fork | Docker, K8s |
| [Trivy](https://github.com/aquasecurity/trivy) | Vulnerability scanner; pin a trusted version | CLI |
| [Wazuh](https://github.com/wazuh/wazuh) | Security monitoring (SIEM) | VM |
| [CrowdSec](https://github.com/crowdsecurity/crowdsec) | Blocks attacking IPs | Direct, Docker |

## 9. Dashboards and everyday apps

| Tool | What it does | Run with |
|---|---|---|
| [Homepage](https://github.com/gethomepage/homepage) | One start page for all services | Docker |
| [Homarr](https://github.com/homarr-labs/homarr) | Drag-and-drop dashboard | Docker |
| [code-server](https://github.com/coder/code-server) | VS Code in the browser | LXC, Docker |
| [Apache Guacamole](https://github.com/apache/guacamole-server) | SSH and RDP from the browser | Docker |
| [BookStack](https://github.com/BookStackApp/BookStack) | Wiki for lab notes | Docker |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Whiteboard and diagrams | Docker |
| [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | Scan and search documents | Docker |
| [Immich](https://github.com/immich-app/immich) | Photo backup | VM, Docker |
| [Jellyfin](https://github.com/jellyfin/jellyfin) | Media server | LXC, Docker |
| [Home Assistant](https://github.com/home-assistant/core) | Smart home | VM |

## Safety rules

- Do not expose admin pages to the internet; use a VPN.
- Change default passwords and keep `.env` files out of Git.
- Update regularly, and take a backup before upgrading.
- Test that you can restore your backups.

## Avoid for new setups

- **ingress-nginx** (Kubernetes community controller): retired in March 2026. Use Traefik. This is not the same project as Nginx Proxy Manager.
- **MinIO community edition**: no longer maintained. Try SeaweedFS.
- **Promtail**: replaced by Grafana Alloy.
- **Flowise**: archived in August 2026. Use Langflow or Dify.

_List prepared December 2026. Check each project's licence and documentation before use._

Hands-on example: [Build App: Bhaskar's Whiteboard](./build-App/)
