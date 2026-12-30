# Proxmox VM build specification

Create three Ubuntu Server 24.04 LTS VMs.

| VM / hostname | Role | vCPU | RAM | Disk | Static IP |
|---|---|---:|---:|---:|---|
| k8s-master | Control plane | 2 | 4 GB | 40 GB | 192.168.0.10 |
| k8s-worker1 | Worker | 2 | 2 GB | 30 GB | 192.168.0.11 |
| k8s-worker2 | Worker | 2 | 2 GB | 30 GB | 192.168.0.12 |

## Proxmox recommendations
- Use a common Ubuntu 24.04 template and clone it three times.
- Use VirtIO NICs and disks; enable QEMU Guest Agent.
- Give every VM a unique hostname, MAC and static IP.
- Configure DNS and a consistent time source.
- Use SSD-backed storage if available.
- Snapshot a clean template before cluster installation.
- Reserve memory for Proxmox and other lab VMs. The planned 64 GB host upgrade gives room for more workloads.

## Network plan — verify before use
| Network | Example CIDR | Purpose |
|---|---|---|
| Home LAN | 192.168.0.0/24 | VM management |
| Pod network | 10.244.0.0/16 | Pod-to-Pod traffic |
| Service network | 10.96.0.0/12 | ClusterIP virtual addresses |

Do not assign Pod/Service CIDRs to VM NICs. Ensure no overlap with router, VPN, VLAN or other lab routes. Configure the selected CNI to match the Pod CIDR.

## Topology
```mermaid
flowchart TB
  L[Student laptop / kubectl] --> CP
  subgraph P[Proxmox]
    subgraph A[Ubuntu 24.04 — 192.168.0.10]
      CP[k8s-master — control plane]
    end
    subgraph B[Ubuntu 24.04 — 192.168.0.11]
      W1[k8s-worker1]
    end
    subgraph C[Ubuntu 24.04 — 192.168.0.12]
      W2[k8s-worker2]
    end
  end
  CP <--> W1
  CP <--> W2
  W1 <--> W2
```

## Preflight checklist
- [ ] All VMs boot and accept SSH.
- [ ] IPs and DNS resolve correctly.
- [ ] Hostnames are unique.
- [ ] Time is synchronised.
- [ ] Nodes can reach each other.
- [ ] Required firewall ports are allowed only between trusted nodes.
- [ ] Pod/Service ranges do not overlap existing networks.

## Important
This three-VM layout has one control-plane node. It is a production-style learning cluster, **not control-plane HA**. True HA requires multiple control-plane nodes, a suitable etcd design and a stable API endpoint.
