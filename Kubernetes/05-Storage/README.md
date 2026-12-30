# 05 — Kubernetes storage

Containers are replaceable. Data that must survive Pod replacement needs an appropriate storage design.

## Lessons
- [Volumes](./Volumes.md)
- [PersistentVolumes](./PersistentVolumes.md)
- [PersistentVolumeClaims](./PersistentVolumeClaims.md)
- [StorageClasses](./StorageClasses.md)

```mermaid
flowchart LR
  APP[Pod] --> PVC[PersistentVolumeClaim]
  PVC --> SC[StorageClass / provisioner]
  SC --> PV[PersistentVolume]
  PV --> DATA[(Underlying storage)]
```

For the first lab, use a local-path provisioner to understand PVC binding. Then compare networked/distributed storage. A local PV is tied to a node and is not automatically highly available.
