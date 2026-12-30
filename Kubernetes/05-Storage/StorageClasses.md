# StorageClasses

A StorageClass describes a class of storage and the provisioner that dynamically creates volumes for PVCs.

```bash
kubectl get storageclass
kubectl describe storageclass <class-name>
```

Home-lab options include local-path provisioners for node-local learning and distributed systems such as Longhorn for multi-node storage exercises. Understand failure modes before treating either as production storage.

## Exercise
Create a PVC that names a StorageClass. Observe dynamic provisioning and test persistence across Pod recreation and node maintenance.
