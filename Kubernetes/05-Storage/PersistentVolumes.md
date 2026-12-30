# PersistentVolumes (PV)

A PersistentVolume represents storage made available by an administrator or provisioner. Important properties include capacity, access modes, reclaim policy, storage class and volume source.

```bash
kubectl get pv
kubectl describe pv <pv-name>
```

A PV can outlive an individual Pod. Whether data survives node failure depends on the storage backend and its design.

## Exercise
Inspect a dynamically provisioned PV after creating a PVC. Record capacity, access mode, StorageClass and reclaim policy.
