# Cluster maintenance

Routine operations include reviewing release notes, upgrading supported versions, draining workers before planned maintenance, patching nodes, monitoring etcd/API health, reviewing certificates and testing backups.

Worker maintenance example:
```bash
kubectl cordon k8s-worker1
kubectl drain k8s-worker1 --ignore-daemonsets --delete-emptydir-data
# Perform planned maintenance on the node.
kubectl uncordon k8s-worker1
```

Understand PodDisruptionBudgets and local ephemeral data before draining. Never run this blindly on production nodes.

## Exercise
Drain a worker in the lab, observe where managed Pods are rescheduled, then uncordon it.
