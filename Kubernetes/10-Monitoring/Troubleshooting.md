# Kubernetes troubleshooting workflow

Troubleshoot from the outside in. Identify the failing layer before changing configuration.

## First checks
```bash
kubectl get nodes -o wide
kubectl get pods -A -o wide
kubectl get events -A --sort-by=.lastTimestamp
kubectl describe pod <pod-name>
kubectl logs <pod-name>
kubectl logs <pod-name> --previous
```

| Symptom | First investigation |
|---|---|
| Pending | Scheduling events, resource requests, taints, PVC binding |
| ImagePullBackOff | Image name/tag, registry access, imagePullSecrets |
| CrashLoopBackOff | Container logs, command, config, probes |
| OOMKilled | Memory use and limits |
| ContainerCreating | CNI, volume mount, runtime events |
| Service has no endpoints | Service selector and Pod labels/readiness |
| DNS failure | CoreDNS, Pod resolv.conf, NetworkPolicy and CNI |

Node checks:
```bash
sudo systemctl status kubelet containerd --no-pager
sudo journalctl -u kubelet -n 100 --no-pager
sudo crictl ps -a
sudo crictl pods
```

## Exercise
Deploy a test workload with an invalid image tag. Diagnose it using describe, events and logs, then fix it.
