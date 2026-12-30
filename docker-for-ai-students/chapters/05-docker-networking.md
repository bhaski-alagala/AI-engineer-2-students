# Chapter 05 — Ports and Docker Networking

**Week 2 · Sunday**

## 5.1 Why do containers need a network?

A website may need to talk to an API. An API may need to talk to a database. Docker networks give containers a way to communicate.

```mermaid
flowchart LR
  B[Browser] -->|host published port| W[Web container]
  W -->|service name: database port| DB[(Database container)]
```

## 5.2 Network types students should know

| Driver | Beginner explanation | Typical use |
|---|---|---|
| bridge | Private network on one Docker host | Most single-host application stacks |
| host | Container shares host network namespace | Special performance/network cases; understand port conflicts and isolation trade-offs |
| none | No normal network connectivity | Isolated tasks |
| overlay | Connects services across Docker hosts in supported multi-host setups | Swarm/multi-host networks |

Do not confuse the Proxmox Linux bridge (such as `vmbr0`) with a Docker bridge network. One connects VM/host network interfaces; the other connects containers on the Docker host.

## 5.3 List and inspect networks

```bash
docker network ls
docker network inspect bridge
```

Create a private custom bridge:

```bash
docker network create classroom-net
docker network ls
docker network inspect classroom-net
```

## 5.4 Connect two containers by name

```bash
docker run -d --name web-one --network classroom-net nginx:alpine
docker run --rm --network classroom-net busybox:1.36 nslookup web-one
```

The temporary BusyBox container looks up the container name using Docker's embedded DNS on the user-defined bridge.

Remove the web container and network:

```bash
docker rm -f web-one
docker network rm classroom-net
```

## 5.5 Publish a port

```bash
docker run -d --name public-web -p 8083:80 nginx:alpine
docker port public-web
curl -I http://localhost:8083
```

The left side is the host port; the right side is the port inside the container. Publishing on all host interfaces may make the application reachable from other machines. Do not publish services unnecessarily.

To bind only to the VM's loopback interface:

```bash
docker run -d --name local-only-web -p 127.0.0.1:8084:80 nginx:alpine
```

This is useful when only local processes or a controlled reverse proxy should reach the port.

## 5.6 Application stack network picture

```mermaid
flowchart TB
  CLIENT[Student browser] -->|VM-IP:8085| HOST[Ubuntu host port 8085]
  HOST --> WEB[Web container]
  subgraph PRIVATE["Docker private bridge network"]
    WEB --> API[API container]
    API --> DB[(Database container)]
  end
```

Only the web service needs a browser-facing published port. The API and database can remain private to the application network.

## 5.7 Diagnose network issues

```bash
docker ps
docker port public-web
docker inspect public-web
docker network ls
docker network inspect bridge
ss -lntp
ip -br address
ip route
```

Check in this order: container running, service listening inside container, correct container port, port published, VM reachable, host firewall/network rules allow the connection.

## 5.8 Lab challenge

Create a custom bridge called `student-net`. Start an Nginx container on it. Use a temporary BusyBox container to resolve the Nginx container by name. Explain why this is better than hard-coding a changing container IP address.

## 5.9 Review

1. What is a port?
2. What does `-p 8080:80` do?
3. What is the default bridge network?
4. What is the advantage of a user-defined bridge?
5. Why should a database port normally not be published to the whole LAN?
