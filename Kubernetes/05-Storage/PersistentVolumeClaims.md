# PersistentVolumeClaims (PVC)

A PVC is a request for storage made by a user or workload.

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: app-data
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```

```bash
kubectl apply -f pvc.yaml
kubectl get pvc
kubectl describe pvc app-data
kubectl get pv
```

A claim can remain Pending if no suitable PV or dynamic provisioner can satisfy it. Access modes do not automatically guarantee shared filesystem semantics.

## Exercise
Mount the PVC into a Pod, write a file, delete/recreate the Pod and verify the file remains.
