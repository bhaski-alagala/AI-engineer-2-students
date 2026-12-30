# Taints and tolerations

A taint repels Pods unless they have a matching toleration. A toleration allows scheduling but does not force a Pod onto a node.

```bash
kubectl taint nodes k8s-worker2 dedicated=training:NoSchedule
kubectl describe node k8s-worker2
```

Pod fragment:
```yaml
tolerations:
  - key: dedicated
    operator: Equal
    value: training
    effect: NoSchedule
```

Remove the lab taint:
```bash
kubectl taint nodes k8s-worker2 dedicated=training:NoSchedule-
```

## Exercise
Taint a worker, deploy a Pod without a toleration, then add a matching toleration and compare.
