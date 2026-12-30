# ReplicaSets

A ReplicaSet ensures that a specified number of Pods with matching labels are running. Deployments normally manage ReplicaSets for you.

```bash
kubectl get rs
kubectl describe rs <replicaset-name>
kubectl get pods --show-labels
```

Do not normally create ReplicaSets directly for application releases. Use Deployments so rolling updates and rollbacks are managed.

## Exercise
Inspect a Deployment's ReplicaSet. Change the Deployment replica count and observe desired/current/ready counts.
