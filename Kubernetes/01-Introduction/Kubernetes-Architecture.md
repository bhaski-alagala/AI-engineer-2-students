# Kubernetes architecture

A cluster has a **control plane** and one or more **worker nodes**.

```mermaid
flowchart TB
  U[Student / Administrator] --> K[kubectl]
  K --> API[kube-apiserver]
  subgraph CP[Control plane — k8s-master]
    API
    ETCD[(etcd — cluster state)]
    SCH[kube-scheduler]
    CM[kube-controller-manager]
    API <--> ETCD
    API --> SCH
    API --> CM
  end
  API <--> W1
  API <--> W2
  subgraph W1[Worker 1]
    K1[kubelet] --> CR1[containerd] --> P1[Pods]
  end
  subgraph W2[Worker 2]
    K2[kubelet] --> CR2[containerd] --> P2[Pods]
  end
```

## Control-plane components
| Component | Responsibility |
|---|---|
| kube-apiserver | Front door to the Kubernetes API |
| etcd | Consistent key-value store for cluster state |
| kube-scheduler | Selects a node for unscheduled Pods |
| kube-controller-manager | Runs controllers that reconcile desired and actual state |
| cloud-controller-manager | Optional cloud-provider integration |

## Worker components
| Component | Responsibility |
|---|---|
| kubelet | Ensures assigned Pods are running |
| Container runtime | Runs containers through CRI, e.g. containerd |
| CNI plugin | Configures Pod networking |
| kube-proxy | Common Service traffic implementation; some CNIs can replace it |

## What happens when a Deployment is created?
1. kubectl sends a request to the API server.
2. API server authenticates, authorises and validates it.
3. Desired state is stored in etcd.
4. Controllers create ReplicaSet and Pod objects.
5. Scheduler selects nodes.
6. Kubelet asks the runtime to start containers.
7. CNI configures Pod networking.
8. Controllers continue reconciling state.

## Observe
```bash
kubectl get nodes -o wide
kubectl get pods -A -o wide
kubectl get events -A --sort-by=.lastTimestamp
```

## Exercise
Identify which component stores state, which chooses a node and which starts containers.
