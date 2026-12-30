# Install K3s (comparison lab)

K3s is a lightweight, CNCF-conformant Kubernetes distribution designed to simplify installation and operations. It is suitable for real workloads; its bundled defaults make it different from a kubeadm-built cluster.

Use a separate disposable VM or separate cluster. Never install K3s over the kubeadm cluster.

## Single-node learning install
```bash
curl -sfL https://get.k3s.io | sh -
sudo k3s kubectl get nodes
sudo systemctl status k3s --no-pager
```

K3s includes containerd by default and provides kubectl through `k3s kubectl`.

## Multi-node concepts
- The first server runs the control-plane services.
- Additional server nodes can form an HA control plane when embedded etcd is configured with an odd number of servers (commonly three).
- Agent nodes join as workers.
- A stable API/registration endpoint and secure token handling are important.

Follow the current K3s HA embedded-etcd guide for exact commands and requirements.

## Compare with kubeadm
| Area | kubeadm | K3s |
|---|---|---|
| Installation | Operator installs/configures components | Installer packages a curated distribution |
| Runtime | Operator installs/configures containerd or CRI-O | Containerd included by default |
| Networking | Operator selects and installs CNI | Flannel is a common default; alternatives supported |
| Ingress | Install and operate separately | Packaged Traefik commonly enabled by default |
| Datastore | Stacked or external etcd commonly used | SQLite for simple single server; embedded etcd/external datastore for HA |
| Learning value | Component-level administration | Lightweight operations and distribution comparison |

## Exercise
Install K3s on a disposable VM. List Pods in kube-system, identify the CNI and ingress controller, and compare installation with kubeadm.

Official docs: https://docs.k3s.io/
