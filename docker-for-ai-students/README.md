# Docker for AI Students — Four-Week Practical Course

**Prepared for:** AI Engineer 2 students  
**Course duration:** 4 weeks · Saturday and Sunday classes  
**Lab platform:** Proxmox VE + Ubuntu Server 24.04 LTS + Docker Engine + Docker Compose v2

Welcome! This course takes you from your first container to running a small AI application stack. Lessons use simple language, pictures made with Mermaid diagrams, short explanations, practical commands, checkpoints, and safe troubleshooting exercises.

> **Learning rule:** Read the explanation, draw the picture, run the command, inspect the result, and explain it in your own words. Never copy a destructive command without understanding it.

## What you will learn

- What virtualization, hypervisors, virtual machines, containers, and Docker mean.
- A short history of Docker and why developers created it.
- How to create an Ubuntu VM in Proxmox and install Docker Engine safely.
- Images, containers, registries, tags, layers, Dockerfiles, and image builds.
- Container ports, DNS, bridge networks, custom networks, and published ports.
- Logs, inspect, exec, stats, health checks, restart policies, and troubleshooting.
- Docker volumes, bind mounts, backups, and persistent application data.
- Docker Compose for multi-container applications.
- How Docker supports AI development: model servers, APIs, notebooks, vector databases, databases, and GPU-enabled inference.
- How to test, document, secure, and present a working AI application stack.

## Course map

| Week | Chapter | Weekend outcome |
|---|---|---|
| 1 | [Chapter 01 — Before Docker: Virtualization and Hypervisors](chapters/01-virtualization-hypervisors.md) | Understand Proxmox, VMs, hypervisor types, and the lab VM plan. |
| 1 | [Chapter 02 — Docker: Story, Ideas, and Architecture](chapters/02-docker-introduction-history.md) | Explain Docker in simple words and identify its main parts. |
| 1 | [Chapter 03 — Install Docker on Ubuntu](chapters/03-install-docker-ubuntu.md) | Create the VM, install Docker, and run the first container. |
| 2 | [Chapter 04 — Images, Containers, Registries, and Dockerfiles](chapters/04-images-containers-dockerfiles.md) | Pull, inspect, run, build, tag, and remove images/containers. |
| 2 | [Chapter 05 — Ports and Docker Networking](chapters/05-docker-networking.md) | Connect containers and publish an application safely. |
| 3 | [Chapter 06 — Logs, Monitoring, and Troubleshooting](chapters/06-logs-monitoring-troubleshooting.md) | Diagnose common container problems using evidence. |
| 3 | [Chapter 07 — Persistent Storage, Volumes, and Backups](chapters/07-storage-volumes-backups.md) | Keep data safe after containers are removed or recreated. |
| 3 | [Chapter 08 — Docker Compose](chapters/08-docker-compose.md) | Run a complete multi-service application from one YAML file. |
| 4 | [Chapter 09 — Docker in the AI World](chapters/09-docker-in-ai-world.md) | Run a CPU-based local model service and understand AI containers. |
| 4 | [Chapter 10 — AI Application Stack and Capstone](chapters/10-ai-stack-capstone.md) | Build, test, document, and present a small AI-ready stack. |
| 4 | [Chapter 11 — Security, Maintenance, and Best Practices](chapters/11-security-maintenance.md) | Apply safe defaults and know what not to expose. |
| 4 | [Chapter 12 — Revision, Practical Exam, and Glossary](chapters/12-revision-exam-glossary.md) | Demonstrate the skills and explain key terms. |

## Weekend teaching rhythm

Each weekend has two sessions. A suggested pattern is:

- **Saturday:** concepts, diagrams, instructor demonstration, guided lab.
- **Sunday:** student hands-on lab, troubleshooting challenge, review quiz, and homework.
- Keep a lab notebook: command, purpose, expected result, actual result, and lesson learned.

## Proxmox lab VM — recommended baseline

Create one dedicated VM per instructor demonstration environment:

| Setting | Recommended value |
|---|---|
| VM name | `docker-ai-lab` |
| Guest OS | Ubuntu Server 24.04 LTS, 64-bit |
| BIOS / machine | SeaBIOS or OVMF; q35 is suitable (use your site's standard) |
| CPU | 4 vCPU, host CPU type if compatible with your cluster |
| RAM | 8 GiB (8192 MiB), ballooning disabled for predictable labs |
| System disk | 64 GiB, SCSI, VirtIO SCSI single, SSD emulation if backed by SSD |
| Optional data disk | 100 GiB separate virtual disk for Docker data/model files |
| Network | VirtIO paravirtualized NIC on the LAN bridge (commonly `vmbr0`) |
| Firmware | Match your Proxmox standards; use UEFI only if you intend to install that way |
| Guest agent | Enable QEMU Guest Agent in VM options and install it in Ubuntu |
| Address | DHCP reservation or static address in your LAN plan |
| Console | Proxmox console for first boot; SSH from trusted admin workstation afterward |

**Host capacity warning:** These are per-VM settings, not a claim that every Proxmox host can run unlimited copies. Leave RAM and CPU for the Proxmox host and other VMs. For your 32 GiB home-lab host, run this one 8 GiB VM first and avoid running multiple large AI models simultaneously. The 100 GiB data disk is optional; the course works with a single 64 GiB disk if storage is limited.

**Storage layout teaching goal:** keep the OS disk and Docker/model-data disk separate where possible. Do not manually move `/var/lib/docker` while Docker is running. See Chapter 07 before changing Docker's data root.

## Suggested network layout

```mermaid
flowchart TB
  P[Proxmox VE host] --> V[Ubuntu Server VM: docker-ai-lab]
  V --> D[Docker Engine]
  D --> N[Docker bridge network]
  N --> W[Web/API container]
  N --> A[AI model service]
  N --> DB[(Database container)]
  U[Student browser / laptop] -->|LAN address : published port| W
```

Use a DHCP reservation or a static address approved for your network. Only publish ports students actually need. Do not expose database or model administration ports to the public internet.

## Instructor validation checklist\n\nBefore teaching, use the [Instructor Pre-Class Validation Checklist](INSTRUCTOR-PRECLASS-VALIDATION.md) to test the actual Proxmox VM, Docker installation, networking, storage, Compose, and CPU-based AI demo. Record results only after running each lab.\n\n## Before the first class

1. Confirm Proxmox has enough free storage, memory, and CPU.
2. Download Ubuntu Server 24.04 LTS ISO from the official Ubuntu download page.
3. Create the VM using Chapter 01.
4. Install Ubuntu Server and apply updates.
5. Confirm SSH and LAN connectivity.
6. Take a Proxmox snapshot while the VM is clean.
7. Install Docker using Chapter 03.
8. Run the verification commands and save screenshots without passwords or tokens.

## Lab safety

- Use a dedicated lab VM, not your Proxmox host, for student commands.
- Do not run random shell scripts from unknown websites.
- Never paste secrets into GitHub, screenshots, terminal recordings, or class notes.
- Avoid `--privileged`, host networking, and mounting the Docker socket unless a lesson specifically explains the risk.
- `docker system prune`, `docker volume prune`, deleting volumes, and removing disks can destroy data. Read the prompt and verify targets.
- Docker-published ports can bypass some host firewall expectations. Validate your firewall and LAN exposure before publishing ports.

## How to use each chapter

Every chapter contains: learning goals, a child-friendly explanation, a diagram, important words, guided commands, expected checks, a hands-on challenge, common mistakes, and review questions. Complete chapters in order.

## Official references

- [Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [Docker Compose documentation](https://docs.docker.com/compose/)
- [Docker networking overview](https://docs.docker.com/engine/network/)
- [Docker volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)
- [Ollama with Docker](https://docs.ollama.com/docker)
- [vLLM Docker deployment](https://docs.vllm.ai/en/latest/deployment/docker/)

---

**Course finish line:** each student can explain the difference between an image and a container, operate Docker from the CLI, use Compose, keep data persistent, inspect logs, diagnose a broken service, and demonstrate a small AI-oriented container stack.
