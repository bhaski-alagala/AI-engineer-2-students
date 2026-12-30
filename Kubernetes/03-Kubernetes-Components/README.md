# 03 — Kubernetes components and workloads

## Lessons
- [Pods](./Pods.md)
- [Deployments](./Deployments.md)
- [ReplicaSets](./ReplicaSets.md)
- [Namespaces](./Namespaces.md)
- [Labels and selectors](./Labels-and-Selectors.md)

## Practice sequence
Create a Pod, inspect it, replace it with a Deployment, scale replicas, update its image, roll back and separate student workloads with Namespaces.

```bash
kubectl get all -A
kubectl describe pod <pod>
kubectl logs <pod>
kubectl get events -A --sort-by=.lastTimestamp
```
