# Scheduling

The scheduler selects a suitable node for each unscheduled Pod based on resource requests, constraints and available capacity.

Features:
- nodeSelector and node affinity
- Pod affinity and anti-affinity
- topology spread constraints
- taints and tolerations
- resource requests

```bash
kubectl get pods -o wide
kubectl describe pod <pod-name>
kubectl get events --sort-by=.lastTimestamp
```

## Exercise
Label worker1 and schedule a test Pod there. Remove the label and observe scheduling of a newly created Pod.
