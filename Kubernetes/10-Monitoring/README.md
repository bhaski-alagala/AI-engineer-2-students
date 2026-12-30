# 10 — Monitoring, logging and troubleshooting

## Lessons
- [Prometheus and Grafana](./Prometheus-and-Grafana.md)
- [Troubleshooting workflow](./Troubleshooting.md)

Monitor node CPU, memory, disk and network; Pod restarts and OOMKilled containers; API server/etcd health; PVC capacity; application latency/errors; certificate expiry and backup success.

```bash
kubectl get nodes
kubectl get pods -A
kubectl top nodes
kubectl top pods -A
kubectl get events -A --sort-by=.lastTimestamp
```
Metrics Server is needed for kubectl top.
