# Kubernetes — From First Cluster to Production Operations

**Prepared by Bhaskar | 2026**

A practical course for students. Learn Kubernetes from first principles through cluster administration, certificates, networking, storage, security, monitoring, upgrades and GitOps.

**Main training platform: kubeadm + containerd on Ubuntu Server 24.04 LTS.**  
**Comparison platform: K3s**, a lightweight, production-capable Kubernetes distribution.

## Learning outcomes
Students will be able to:
- Explain control-plane and worker components, etcd and reconciliation.
- Build and maintain a kubeadm cluster.
- Understand Kubernetes PKI, TLS, kubeconfig, CSRs and certificate renewal.
- Explain CNI, Pod, Service, DNS, Ingress and LoadBalancer networking.
- Deploy applications with Deployments, Helm and persistent storage.
- Apply RBAC, NetworkPolicies and resource controls.
- Monitor, troubleshoot, upgrade, back up and recover a cluster.
- Deploy applications through GitOps.

## Why kubeadm first?
Kubeadm makes students install and operate the standard Kubernetes components explicitly. This is the better primary path for learning cluster administration in depth. K3s is not a toy: it is suitable for real workloads, but packages and manages more of the stack to simplify operations.

| Platform | Role in this course |
|---|---|
| **kubeadm** | Main production-style cluster administration lab |
| **K3s** | Compare a lightweight distribution and its operational choices |
| Minikube | Optional laptop sandbox |
| kind | Optional disposable CI/testing clusters |
| Talos Linux | Advanced extension: immutable Kubernetes-focused OS |

## Course map
| Chapter | Topic |
|---|---|
| [01 Introduction](./01-Introduction/README.md) | What is Kubernetes, architecture, Docker comparison |
| [02 Installation](./02-Kubernetes-Installation/README.md) | Proxmox build, Ubuntu preparation, kubeadm, K3s, kubectl |
| [03 Components](./03-Kubernetes-Components/README.md) | Pods, Deployments, ReplicaSets, Namespaces, labels |
| [04 Networking](./04-Networking/README.md) | CNI, Pod IPs, Services, DNS, Ingress, LoadBalancer |
| [05 Storage](./05-Storage/README.md) | Volumes, PV, PVC, StorageClasses |
| [06 Configuration](./06-Configuration/README.md) | ConfigMaps, Secrets, environment variables |
| [07 Helm](./07-Helm/README.md) | Charts, values, releases |
| [08 Advanced administration](./08-Advanced/README.md) | Scheduling, RBAC, policies, resources |
| [09 Certificates and PKI](./09-Certificates/README.md) | CA, API certificates, kubelet identity, CSR, renewal |
| [10 Monitoring](./10-Monitoring/README.md) | Metrics, logs, Prometheus, Grafana, troubleshooting |
| [11 DevOps and GitOps](./11-DevOps-GitOps/README.md) | CI/CD, registry, Argo CD |
| [12 Backup and recovery](./12-Backup-and-Recovery/README.md) | etcd snapshots and restore planning |
| [13 Projects](./13-Projects/README.md) | Guided application projects and capstone |
| [Examples](./examples/README.md) | Reusable manifests |
| [Pictures and diagrams](./pictures/README.md) | Architecture, infrastructure and network visuals |

## Proxmox classroom cluster — build specification
Use Ubuntu Server 24.04 LTS on all three VMs.

| VM | Role | vCPU | RAM | Disk | Static IP |
|---|---|---:|---:|---:|---|
| k8s-master | Control plane | 2 | 4 GB | 40 GB | 192.168.0.10 |
| k8s-worker1 | Worker | 2 | 2 GB | 30 GB | 192.168.0.11 |
| k8s-worker2 | Worker | 2 | 2 GB | 30 GB | 192.168.0.12 |

Use VirtIO NICs and disks, QEMU Guest Agent, unique hostnames, static addresses, working DNS and synchronised time. Start with these allocations; increase worker memory when running monitoring, databases or larger applications. Reserve RAM for Proxmox and other VMs. A 64 GB host upgrade gives room for additional workloads.

### Network plan (verify before use)
| Network | Example CIDR | Purpose |
|---|---|---|
| Home LAN | 192.168.0.0/24 | VM management |
| Pod network | 10.244.0.0/16 | Pod-to-Pod networking |
| Service network | 10.96.0.0/12 | ClusterIP virtual addresses |

These are examples. Ensure no overlap with LAN, VPN, routed networks or other clusters. Configure the selected CNI to match the Pod CIDR.

### Important: this is not control-plane HA
The requested three-VM design has one control-plane node. It is excellent for learning and classroom workloads, but if k8s-master fails the API/control plane is unavailable. True HA requires multiple control-plane nodes, an appropriate etcd design and a stable API endpoint. We will add a separate HA extension later.

## Teaching style
Every chapter should contain a simple explanation, diagram, why it matters, copy/paste commands, expected verification, hands-on exercise, troubleshooting and a knowledge check.

## Safety rules
- Never publish kubeconfig files, private keys, CA keys, join tokens or credentials.
- Do not expose the Kubernetes API or dashboards directly to the public internet.
- Give students namespace-scoped RBAC, not cluster-admin.
- Pin versions and follow supported upgrade procedures.
- Back up etcd and application data separately; test restoration.

## Official references
- [Kubernetes docs](https://kubernetes.io/docs/)
- [kubeadm installation](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/)
- [kubeadm cluster creation](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/)
- [K3s docs](https://docs.k3s.io/)
- [Kubernetes networking](https://kubernetes.io/docs/concepts/services-networking/)
- [Kubernetes certificates](https://kubernetes.io/docs/setup/best-practices/certificates/)

*Bhaskar's guide — Prepared for student learning, 2026.*
