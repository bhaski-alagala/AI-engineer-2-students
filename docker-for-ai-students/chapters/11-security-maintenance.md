# Chapter 11 — Security, Maintenance, and Best Practices

**Week 4 · Sunday**

## 11.1 A container is not automatically safe

Containers provide isolation features, but a careless configuration can expose the host or sensitive data. Treat images and containers as software you must maintain.

## 11.2 Safer habits

- Use official or trusted images. Check publisher, documentation, tags, and image provenance.
- Prefer specific version tags or digests for repeatable environments.
- Do not run every container as root where the image supports a non-root user.
- Avoid `--privileged` unless a justified, controlled requirement exists.
- Avoid mounting `/var/run/docker.sock` into application containers; access to it can provide powerful host control.
- Publish only required ports. Bind to loopback for local-only tools.
- Keep secrets out of Dockerfiles, Git history, images, screenshots, and logs.
- Keep Docker Engine, host OS, and images updated through a tested process.
- Set resource limits thoughtfully.
- Back up persistent data and test restores.
- Do not expose Docker's remote daemon API without a carefully designed secure transport and access control.

## 11.3 Understand a risky command

```bash
docker run --privileged ...
```

This grants extensive capabilities and device access to a container. It is not a normal beginner default.

```bash
-v /var/run/docker.sock:/var/run/docker.sock
```

This exposes the Docker daemon socket. A process that can control the daemon can often obtain host-level control. Avoid it in student application containers.

## 11.4 Maintenance commands

```bash
docker ps -a
docker image ls
docker volume ls
docker network ls
docker system df
docker image inspect IMAGE
docker container inspect CONTAINER
```

Only remove objects after identifying what uses them. Broad cleanup commands can delete images, stopped containers, networks, and volumes.

## 11.5 Updates

A safe pattern:
1. Read release notes and security advisories.
2. Update in a test environment.
3. Pull the intended image version.
4. Recreate the service.
5. Run application and data checks.
6. Keep a rollback plan and a backup.

## 11.6 Student activity

Inspect one Compose file and identify:
- exposed ports,
- mounted volumes,
- environment variables,
- service users,
- restart policies,
- networks,
- any secrets or unsafe privileges.

## 11.7 Review

1. Why is Docker group access powerful?
2. Why should a database not be published publicly?
3. Why is the Docker socket sensitive?
4. What makes a backup useful?
5. Why should production image versions be controlled?
