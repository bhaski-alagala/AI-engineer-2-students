# Chapter 04 — Images, Containers, Registries, and Dockerfiles

**Week 2 · Saturday**

## 4.1 Image versus container

An image is a packaged template. A container is an instance created from it. You can create multiple containers from the same image.

```mermaid
flowchart TB
  I[One image: nginx:alpine]
  I --> C1[Container: web-1]
  I --> C2[Container: web-2]
  I --> C3[Container: web-3]
```

## 4.2 Find and download images

```bash
docker search nginx
docker pull nginx:alpine
docker image ls
docker image inspect nginx:alpine
docker image history nginx:alpine
```

A tag such as `alpine` is a human-friendly reference to an image version. Tags can move over time. For repeatable and production deployments, pin trusted versions and, where appropriate, digests.

## 4.3 Run and inspect containers

```bash
docker run -d --name web-demo -p 8081:80 nginx:alpine
docker ps
docker ps -a
docker inspect web-demo
docker top web-demo
docker stats --no-stream
```

## 4.4 Container lifecycle

```mermaid
stateDiagram-v2
  [*] --> Created
  Created --> Running: start
  Running --> Paused: pause
  Paused --> Running: unpause
  Running --> Stopped: stop / process exits
  Stopped --> Running: start
  Stopped --> Removed: rm
  Removed --> [*]
```

Practice:

```bash
docker stop web-demo
docker start web-demo
docker restart web-demo
docker rename web-demo web-class
docker stop web-class
docker rm web-class
```

## 4.5 Run a command inside a container

```bash
docker run -d --name tools-demo alpine:3.20 sleep 3600
docker exec -it tools-demo sh
```

Inside the container:

```sh
cat /etc/os-release
hostname
exit
```

Then:

```bash
docker rm -f tools-demo
```

## 4.6 Build your own image with a Dockerfile

Create a folder:

```bash
mkdir -p ~/docker-course/hello-web
cd ~/docker-course/hello-web
```

Create `index.html`:

```html
<h1>Hello, Docker students!</h1>
<p>This page is served from our own image.</p>
```

Create a file named `Dockerfile`:

```dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
```

Build and run:

```bash
docker build -t student-hello-web:1.0 .
docker image ls
docker run -d --name student-page -p 8082:80 student-hello-web:1.0
curl http://localhost:8082
```

```mermaid
flowchart LR
  DF[Dockerfile] -->|docker build| IMG[student-hello-web image]
  HTML[index.html] -->|COPY| IMG
  IMG -->|docker run| CONT[student-page container]
  CONT -->|HTTP| USER[Browser]
```

## 4.7 Image layers — simple idea

Many image instructions add filesystem layers. Docker can reuse unchanged layers between builds. This can save download time and storage. A container adds its own writable layer above the image's read-only layers.

```mermaid
flowchart TB
  W[Container writable layer]
  L3[Application files layer]
  L2[Runtime packages layer]
  L1[Base image layer]
  W --> L3 --> L2 --> L1
```

## 4.8 Tags and publishing (optional instructor demonstration)

```bash
docker tag student-hello-web:1.0 YOUR_DOCKERHUB_USERNAME/student-hello-web:1.0
```

Only publish when the student has an account and understands image visibility. Do not put passwords or access tokens in commands saved to Git history. Use an approved secure login method and keep private images private.

## 4.9 Clean up carefully

```bash
docker stop student-page
docker rm student-page
docker image rm student-hello-web:1.0
```

Do not use broad prune commands until students understand what will be removed.

## 4.10 Review and challenge

1. Pull an image and record its repository and tag.
2. Run two containers from the same image using different host ports.
3. Inspect one container.
4. Build the custom web image.
5. Explain why deleting a container does not automatically delete its image.
