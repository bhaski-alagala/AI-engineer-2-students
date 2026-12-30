# What is Kubernetes?

Kubernetes (K8s) is an open-source platform for managing containerised applications across one or more machines.

Running one container manually is simple. Running many copies across several servers, replacing failed workloads, exposing stable endpoints and rolling out updates requires coordination. Kubernetes automates much of this work.

## The key idea: desired state
You declare what you want: for example, three replicas of a web app using a particular image. Kubernetes controllers continually compare desired state with observed state and reconcile differences.

## What Kubernetes provides
- Scheduling Pods onto suitable nodes.
- Replacing failed Pods managed by controllers.
- Service discovery and load distribution.
- Configuration and secret APIs.
- Persistent storage integration.
- Rolling updates and rollbacks.
- APIs for automation and administration.

Kubernetes does not automatically make an application secure, highly available or backed up. Those outcomes require good application and infrastructure design.

## Vocabulary
| Term | Meaning |
|---|---|
| Cluster | Complete Kubernetes environment |
| Node | Machine participating in the cluster |
| Pod | Smallest deployable unit; contains one or more related containers |
| Deployment | Maintains a desired number of Pods |
| Service | Stable network endpoint for a group of Pods |
| Namespace | Logical partition for namespaced resources |
| kubectl | CLI client for the Kubernetes API |

## Try it after installation
```bash
kubectl get nodes
kubectl get pods -A
kubectl cluster-info
```

## Exercise
Explain the difference between starting a container manually and asking a Deployment to maintain three replicas.

**Remember:** Kubernetes is an API-driven control system, not merely a command that starts containers.
