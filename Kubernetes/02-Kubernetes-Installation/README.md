# 02 — Kubernetes installation

**Main lab:** kubeadm + containerd on three Ubuntu Server 24.04 LTS VMs in Proxmox.

## Lessons
- [Proxmox VM build specification](./Proxmox-VM-Build-Spec.md)
- [Prepare Ubuntu nodes](./Prepare-Ubuntu-Nodes.md)
- [Install kubeadm cluster](./Install-Kubeadm.md)
- [Install K3s for comparison](./Install-K3s.md)
- [Install and configure kubectl](./Install-kubectl.md)

Before starting, verify static IPs, DNS, time sync, node connectivity, firewall rules and non-overlapping Pod/Service CIDRs. Install the same supported Kubernetes minor version on all kubeadm nodes.

**Expected result:** `kubectl get nodes -o wide` shows one control-plane and two worker nodes in Ready state.

The package repository is version-specific. Check the official installation page for the current supported release before class.
