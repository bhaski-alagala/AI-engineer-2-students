# Chapter 12 — Revision, Practical Exam, and Glossary

**Week 4 · Sunday · Course finish**

## 12.1 Quick revision map

```mermaid
flowchart TB
  VM[Proxmox VM] --> OS[Ubuntu Server]
  OS --> ENG[Docker Engine]
  ENG --> IMG[Image]
  IMG --> CT[Container]
  CT --> NET[Network]
  CT --> VOL[Persistent volume]
  COMP[Compose YAML] --> ENG
  LOG[Logs / inspect / stats] --> DEBUG[Troubleshooting]
  CT --> AI[AI services and model servers]
```

## 12.2 Quick command sheet

| Task | Command |
|---|---|
| Show Docker version | `docker version` |
| Show daemon info | `docker info` |
| Download image | `docker pull IMAGE:TAG` |
| List images | `docker image ls` |
| Run container | `docker run ...` |
| Running containers | `docker ps` |
| All containers | `docker ps -a` |
| Container logs | `docker logs CONTAINER` |
| Inspect container | `docker inspect CONTAINER` |
| Enter container | `docker exec -it CONTAINER sh` |
| List networks | `docker network ls` |
| List volumes | `docker volume ls` |
| Compose start | `docker compose up -d` |
| Compose status | `docker compose ps` |
| Compose logs | `docker compose logs -f` |
| Compose stop/remove | `docker compose down` |
| Storage usage | `docker system df` |

## 12.3 Written quiz

1. What is a hypervisor?
2. Explain Type 1 and Type 2 hypervisors.
3. What problem did Docker make easier for developers?
4. What is the difference between an image and a container?
5. What is a registry?
6. What is a Dockerfile?
7. Explain host port and container port.
8. What is a user-defined bridge network?
9. Why do containers need volumes?
10. What does Docker Compose manage?
11. What command shows container logs?
12. What is the difference between a container being running and being healthy?
13. Why should database ports be private?
14. Name two ways Docker is used in AI projects.
15. What extra setup is needed for NVIDIA GPU access?

## 12.4 Practical exam

Students must complete these tasks without copying a classmate:
1. Show Docker and Compose versions.
2. Pull an image and explain its tag.
3. Start an Nginx container with a published port.
4. Read its logs and inspect it.
5. Create a custom network and resolve a container by name.
6. Create a named volume and demonstrate persistent data.
7. Start a Compose project with two services.
8. Diagnose a deliberately incorrect host port.
9. Explain how an AI model service can be connected to an API.
10. Identify one secret-handling and one network-exposure risk.

## 12.5 Glossary

| Word | Meaning |
|---|---|
| Hypervisor | Software layer that creates and manages VMs |
| VM | Virtual machine with virtual hardware and a guest OS |
| Host | Physical or operating-system machine running virtualization/runtime software |
| Guest OS | Operating system inside a VM |
| Docker Engine | Software that manages Docker containers and related objects |
| Daemon | Background service that manages Docker objects |
| CLI | Command-line interface |
| Image | Packaged, read-only template used to create containers |
| Container | Isolated running or stopped instance of an image |
| Registry | Service that stores and distributes images |
| Tag | Human-readable image reference such as `alpine` or `1.0` |
| Dockerfile | Text instructions used to build an image |
| Port | Number used to direct network traffic to a service |
| Bridge | Network driver connecting containers on one Docker host |
| Volume | Docker-managed persistent data storage |
| Bind mount | Mount connecting a host path to a container path |
| Compose | Tool for defining and running multi-container applications |
| Log | Record of application or service output |
| Health check | Test indicating whether a service is functioning as expected |
| Model server | Service that loads a model and responds to inference requests |
| Embedding | Numeric representation of data used for similarity/search tasks |
| Vector database | Database designed to store/search vector representations |
| RAG | Retrieval-augmented generation: retrieve relevant context before generating an answer |

## 12.6 Course completion

A student completes the course when they can explain the architecture, run and inspect containers, use networking and Compose, preserve data with volumes, troubleshoot using logs, and demonstrate an AI-related service or architecture diagram.
