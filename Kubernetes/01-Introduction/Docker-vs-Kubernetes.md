# Docker vs Kubernetes

Docker and Kubernetes solve related but different problems.

| Topic | Docker Engine / Compose | Kubernetes |
|---|---|---|
| Purpose | Build/run containers; Compose describes multi-container apps | Orchestrate workloads across a cluster |
| Unit | Container / Compose service | Pod and workload controllers |
| Scheduling | Usually a Docker host | Scheduler selects cluster nodes |
| Desired state | Compose can recreate services on a host | Controllers reconcile cluster state |
| Networking | Bridge networks and published ports | Pod network, Services, Ingress/Gateway |
| Storage | Bind mounts and Docker volumes | Volumes, PV, PVC, StorageClasses |
| Scaling | Compose replicas with limitations | Deployments, StatefulSets, autoscaling |

Kubernetes does not require Docker Engine. It uses the Container Runtime Interface (CRI); containerd and CRI-O are common. Docker-built OCI images can run in Kubernetes. Docker Engine itself needs an adapter such as cri-dockerd if used as the runtime.

## Mental model
- Docker builds and runs individual containers.
- Docker Compose describes an app across containers on a host.
- Kubernetes manages workloads across cluster nodes.

## Exercise
Take a Compose file from the Docker course. Map services to Deployments, published ports to Services, environment variables to ConfigMaps/Secrets and volumes to PVCs.
