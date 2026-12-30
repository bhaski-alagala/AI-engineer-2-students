# Resource requests and limits

- Request: amount used by scheduler when placing a Pod.
- Limit: maximum resource amount enforced for supported resources.

```yaml
resources:
  requests:
    cpu: 100m
    memory: 128Mi
  limits:
    cpu: 500m
    memory: 256Mi
```

CPU is measured in cores or millicores; memory uses Mi and Gi. A container exceeding its memory limit may be terminated with OOMKilled.

```bash
kubectl describe pod <pod-name>
kubectl top nodes
kubectl top pods -A
```

Metrics Server is needed for kubectl top.

## Exercise
In a disposable namespace, test a workload with a deliberately low memory limit and observe its status. Never run stress tests on shared production workloads.
