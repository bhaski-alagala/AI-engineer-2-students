# LoadBalancer Service

A Service of type LoadBalancer asks an implementation to provide an external address and forward traffic to the Service.

In public cloud, a cloud controller commonly provisions a provider load balancer. In a home lab, install an implementation such as MetalLB.

## Bare-metal lab
1. Install MetalLB using its official guide.
2. Configure an address pool from unused LAN IPs.
3. Exclude those addresses from DHCP and ensure they are not in use.
4. Create a Service with type LoadBalancer.
5. Verify the assigned external IP and test access.

Do not use node IPs or the router address as the MetalLB pool. Coordinate address allocation with the network administrator.

```bash
kubectl get svc
kubectl describe svc <service-name>
```

## Exercise
Expose a web Deployment with LoadBalancer and compare it with NodePort.
