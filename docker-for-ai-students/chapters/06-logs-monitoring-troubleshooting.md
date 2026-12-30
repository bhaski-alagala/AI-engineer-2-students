# Chapter 06 — Logs, Monitoring, and Troubleshooting

**Week 3 · Saturday**

## 6.1 Be a container detective

When an application fails, do not guess. Collect evidence. Check its state, logs, configuration, network, storage, and resource use.

```mermaid
flowchart TD
  X[Application not working] --> S[Check docker ps -a]
  S --> L[Read docker logs]
  L --> I[Inspect configuration]
  I --> R[Check ports, network, storage, resources]
  R --> F[Fix one cause and test again]
```

## 6.2 Useful commands

```bash
docker ps
docker ps -a
docker logs CONTAINER_NAME
docker logs --tail 100 CONTAINER_NAME
docker logs -f CONTAINER_NAME
docker inspect CONTAINER_NAME
docker stats
docker stats --no-stream
docker top CONTAINER_NAME
docker events --since 10m
```

Replace `CONTAINER_NAME` with a real container name.

## 6.3 Create a deliberate failure

Start a container with a port that is probably already in use only after checking your lab:

```bash
docker run -d --name demo-web -p 8080:80 nginx:alpine
```

Now try to start another container publishing the same host port:

```bash
docker run -d --name demo-web-2 -p 8080:80 nginx:alpine
```

Expected: Docker reports that the address/port is already allocated. Fix it by choosing a different host port, for example `-p 8086:80`.

Remove the test containers:

```bash
docker rm -f demo-web demo-web-2
```

## 6.4 Common symptoms

| Symptom | Possible cause | Evidence and next check |
|---|---|---|
| Container exits immediately | Main process completed or crashed | `docker ps -a`, `docker logs` |
| Restart loop | Application config or dependency error | `docker logs`, inspect health/restart status |
| Browser cannot connect | Port not published, wrong address, or service not listening | `docker port`, `ss -lntp`, logs |
| Name lookup fails | Containers are not on same user-defined network or service name is wrong | `docker network inspect` |
| Data disappeared | Data was written only to container writable layer | Inspect mounts; create a volume/bind mount |
| Disk full | Images, layers, logs, or model files consume storage | `df -h`, `docker system df` |
| Out of memory | Container or VM lacks memory | `docker stats`, `free -h`, system logs |
| Permission denied | Host path ownership or container user mismatch | Inspect mount path and process UID/GID |

## 6.5 Health checks

A running container is not necessarily a healthy application. A health check can test whether the service is ready.

Example Dockerfile:

```dockerfile
FROM nginx:alpine
HEALTHCHECK --interval=30s --timeout=3s --retries=3 CMD wget -q --spider http://127.0.0.1/ || exit 1
```

Build and run the image, then inspect:

```bash
docker inspect --format='{{.State.Health.Status}}' CONTAINER_NAME
```

Not every image includes the tool used by a health-check command. Choose a check supported by the image.

## 6.6 Docker daemon logs on Ubuntu

```bash
sudo systemctl status docker --no-pager
sudo journalctl -u docker -n 100 --no-pager
sudo journalctl -u containerd -n 100 --no-pager
```

## 6.7 Resource checks

```bash
free -h
df -h
df -i
uptime
top
docker stats
docker system df
```

Use resource limits when appropriate, but do not add arbitrary low limits that cause AI model loading to fail.

## 6.8 A safe troubleshooting routine

1. Capture the exact error text.
2. Identify which layer is failing: VM, Docker daemon, image, container, network, storage, or application.
3. Run one diagnostic command at a time.
4. Change one thing at a time.
5. Retest and record what changed.
6. Remove only disposable test objects.

## 6.9 Review

Students receive a broken test service and must produce a short incident note: symptom, evidence, cause, fix, and verification. Never accept “I restarted it and it worked” as the full explanation.
