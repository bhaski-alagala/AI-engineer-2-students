# Chapter 02 — Docker: Story, Ideas, and Architecture

**Week 1 · Saturday/Sunday**

## 2.1 The lunchbox story

Imagine packing lunch for a school trip. You put the food, spoon, napkin, and instructions into one lunchbox. Wherever you take the lunchbox, the packed items are together.

Docker helps developers package an application and the things it needs into an image. A container is a running instance created from that image.

This does not mean every computer is identical or that containers remove every environment difference. It makes application packaging and execution much more repeatable.

```mermaid
flowchart LR
  CODE[Application code] --> IMAGE[Docker image]
  DEP[Required libraries] --> IMAGE
  CONFIG[Runtime configuration] --> RUN[Container]
  IMAGE --> RUN
  RUN --> APP[Running application]
```

## 2.2 A little Docker history

Docker began as a project inside **dotCloud**, a platform-as-a-service company founded by **Solomon Hykes**. Docker was publicly demonstrated by Hykes at PyCon on **March 15, 2013**. The project helped solve a practical developer problem: applications were difficult to package and ship consistently to servers. The technology became popular as an open-source way to build, share, and run applications in containers. dotCloud later focused the company on Docker and became Docker, Inc.

```mermaid
timeline
  title A short Docker story
  2013 : Public demonstration at PyCon
       : Docker released as an open-source project
  Later : Community and ecosystem grow
  Today : Containers are used for apps, testing, data and AI services
```

Docker did not invent every container concept. Linux isolation and resource-control technologies existed earlier; Docker made a developer-friendly workflow and packaging experience widely accessible.

## 2.3 What is Docker?

Docker is a platform and toolset for building, distributing, and running applications in containers. Docker Engine is the core engine used to manage images, containers, networks, and storage.

Think of the parts like a school kitchen:

| Docker word | Child-friendly comparison | Meaning |
|---|---|---|
| Image | Recipe/cardboard kit | Read-only template used to create containers |
| Container | Prepared lunchbox | A running or stopped instance of an image |
| Registry | Store/library | Place to publish and download images |
| Dockerfile | Recipe instructions | Text file describing how to build an image |
| Volume | A reusable cupboard | Data storage that outlives a container |
| Network | School corridor | Lets containers communicate |
| Compose | Whole event plan | Defines and runs multiple services together |

## 2.4 Docker architecture

```mermaid
flowchart TB
  USER[Student uses docker command] --> CLI[Docker CLI]
  CLI --> API[Docker Engine API]
  API --> D[Docker daemon]
  D --> IM[Images]
  D --> C[Containers]
  D --> N[Networks]
  D --> V[Volumes]
  D <-->|pull / push| R[Image registry]
```

The Docker CLI sends requests to the Docker daemon through the Docker API. The daemon manages Docker objects. Images can be pulled from or pushed to registries.

## 2.5 What happens when you run a container?

```mermaid
sequenceDiagram
  participant S as Student
  participant CLI as Docker CLI
  participant D as Docker Engine
  participant R as Registry
  participant C as Container
  S->>CLI: docker run hello-world
  CLI->>D: Create/run request
  D->>R: Download image if missing
  R-->>D: Image layers
  D->>C: Create and start container
  C-->>S: Print message and exit
```

## 2.6 Docker is not a virtual machine

Docker on Linux uses the Linux kernel's isolation features. It does not normally boot a complete separate Linux kernel for every container. A VM is still valuable for a separate operating system, kernel, stronger boundary, or different platform.

## 2.7 First look at Docker objects

After Chapter 03 installation, these commands will work:

```bash
docker version
docker info
docker image ls
docker container ls
docker network ls
docker volume ls
```

Do not worry if lists are empty. An empty list simply means that object has not been created yet.

## 2.8 Student activity: teach the lunchbox

In pairs, one student explains an image and another explains a container using the lunchbox comparison. Then draw the Docker architecture and label CLI, daemon, image, container, network, volume, registry.

## 2.9 Review questions

1. Which company did Docker begin inside?
2. Who publicly demonstrated Docker at PyCon in 2013?
3. Is an image the same as a running container?
4. What does a registry store?
5. Does a normal Linux container boot its own Linux kernel?
