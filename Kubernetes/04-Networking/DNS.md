# Kubernetes DNS

Cluster DNS lets Pods find Services by name instead of hard-coding Pod IPs. A common Service DNS name is `<service>.<namespace>.svc.cluster.local`.

```bash
kubectl get pods -n kube-system
kubectl get svc -n kube-system
kubectl exec -it <pod-name> -- cat /etc/resolv.conf
```

Test name resolution from a temporary Pod that contains nslookup or dig.

## Troubleshooting
- Check CoreDNS Pods are Ready.
- Check Service name and namespace.
- Inspect Pod DNS policy and resolv.conf.
- Check CNI connectivity and NetworkPolicies.
- Inspect CoreDNS logs.

## Exercise
Create a Service in namespace training and resolve it from Pods in the same and another namespace.
