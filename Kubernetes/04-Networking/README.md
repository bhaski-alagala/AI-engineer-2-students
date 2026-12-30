# 04 — Kubernetes networking

Do not confuse a node IP, Pod IP, Service IP and external IP.

## Lessons
- [CNI and networking model](./CNI-and-Networking-Model.md)
- [Install Calico for the kubeadm lab](./Install-Calico.md)
- [ClusterIP](./ClusterIP.md)
- [NodePort](./NodePort.md)
- [LoadBalancer](./LoadBalancer.md)
- [Ingress](./Ingress.md)
- [DNS](./DNS.md)
- [Advanced networking](./Advanced-Networking.md)

| Network/resource | Purpose |
|---|---|
| Node network | VM/host connectivity, e.g. 192.168.0.10-12 |
| Pod network | Unique IP per Pod and cross-node Pod connectivity |
| Service network | Virtual IPs for stable discovery |
| ClusterIP | Internal Service endpoint |
| NodePort | Exposes a Service on a port of each node |
| LoadBalancer | Requests an external load-balancer implementation |
| Ingress | HTTP/HTTPS routing implemented by an Ingress controller |

Kubernetes defines APIs and behaviours, but CNI implements Pod networking. Service proxying may be handled by kube-proxy or a CNI such as Cilium. NetworkPolicy enforcement depends on the network plugin.

## Troubleshooting
```bash
kubectl get pods -A -o wide
kubectl get svc -A
kubectl get endpointslices -A
kubectl get networkpolicy -A
kubectl get events -A --sort-by=.lastTimestamp
```
