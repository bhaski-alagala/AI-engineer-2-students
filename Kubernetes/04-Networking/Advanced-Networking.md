# Advanced Kubernetes networking

After students understand Pod, Service, DNS and Ingress, study the data plane and routing choices.

## 1. Overlay vs native routing

| Mode | Explanation | Learning point |
|---|---|---|
| Overlay | Encapsulates Pod traffic between nodes, often with VXLAN or Geneve | Works over ordinary node IP connectivity; adds encapsulation |
| Native routing | Uses the underlying network's routes to reach Pod CIDRs | Requires route distribution and network integration |
| BGP | Exchanges routes between network peers | Commonly used for routed bare-metal designs |
| eBPF data plane | Uses eBPF programs in the Linux kernel for networking/policy/observability | Advanced Cilium learning topic |

## 2. kube-proxy and Service routing
Kube-proxy commonly programs packet-forwarding rules for Services. Depending on configuration it can use iptables or IPVS. Some CNI implementations, including Cilium, can replace kube-proxy with an eBPF-based Service implementation.

Do not assume every cluster uses the same packet path. Inspect the selected CNI and kube-proxy configuration.

## 3. IPv4, IPv6 and dual-stack
A dual-stack cluster needs consistent configuration across the API server, node networking, Pod networking and Services. Plan address ranges and routing before enabling it; do not simply add a second IP range to a running cluster.

## 4. NetworkPolicy
Teach ingress and egress policies, namespace selectors, Pod selectors, ports, default-deny patterns and DNS allowances. Verify enforcement with test Pods.

## 5. Network troubleshooting checklist
- Is node-to-node connectivity working?
- Are CNI agents healthy on every node?
- Does every Pod receive an address from the configured Pod CIDR?
- Can Pods on different nodes communicate?
- Do Service EndpointSlices contain ready backends?
- Is kube-proxy or the CNI Service implementation healthy?
- Does CoreDNS resolve Service names?
- Is a NetworkPolicy blocking traffic?
- Does the router/firewall know how to reach any advertised Pod/Service addresses?

## Student challenge
Compare Flannel overlay networking with Calico routing or Cilium eBPF on separate disposable clusters. Draw the packet path for a Pod calling a ClusterIP Service on another node.

References:
- https://kubernetes.io/docs/concepts/services-networking/
- https://docs.cilium.io/
- https://docs.tigera.io/calico/latest/
