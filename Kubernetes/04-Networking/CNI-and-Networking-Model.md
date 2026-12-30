# CNI and the Kubernetes networking model

CNI means Container Network Interface. CNI plugins configure Pod interfaces and connectivity. Kubernetes does not implement the complete Pod network itself.

## Network model
- Each Pod receives its own IP address.
- Containers in one Pod share its network namespace and can communicate over localhost.
- Pods can communicate across nodes, subject to network policy.
- Services provide stable virtual addresses for changing Pod backends.
- NetworkPolicy enforcement requires a compatible network implementation.

## CNI comparison
| CNI | Learning focus |
|---|---|
| Flannel | Simple overlay networking; good first introduction |
| Calico | Routing, IPAM and NetworkPolicy |
| Cilium | eBPF networking, policy, visibility and optional kube-proxy replacement |
| Canal | Flannel networking with Calico policy components |

Choose one primary CNI per cluster. Do not install a second primary CNI without a documented migration plan.

## Lab CIDRs
Node LAN: 192.168.0.0/24. Example Pod CIDR: 10.244.0.0/16. Example Service CIDR: 10.96.0.0/12. Check for overlap with LAN, VPN and other routes. Configure CNI to match kubeadm's Pod CIDR.

## Exercise
Deploy two Pods on different nodes, inspect their IPs and test connectivity. Repeat on a disposable cluster with another CNI and compare.

Reference: https://kubernetes.io/docs/concepts/cluster-administration/networking/
