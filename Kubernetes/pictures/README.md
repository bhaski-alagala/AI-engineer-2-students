# Kubernetes pictures and diagrams

Keep course visuals here so chapters can reuse them.

| Suggested filename | Purpose |
|---|---|
| kubernetes-cluster-architecture.webp | Control plane and worker architecture |
| proxmox-kubernetes-infrastructure.webp | Three-VM Proxmox lab with IP addresses |
| kubernetes-networking.webp | Node, Pod, Service and external traffic |
| kubernetes-pki-certificate-flow.webp | CA, API server and client certificate trust |
| kubernetes-storage-flow.webp | Pod → PVC → PV → storage backend |

Link images from a chapter with relative Markdown paths, e.g.
```markdown
![Kubernetes architecture](../pictures/kubernetes-cluster-architecture.webp)
```

Prefer editable Mermaid source in Markdown or keep source diagrams beside exported images. The architecture and Proxmox build chapters already contain Mermaid diagrams.

Only add clear, readable, appropriately licensed images. Remove passwords, tokens, private keys and personal information from screenshots.
