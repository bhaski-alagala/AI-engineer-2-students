# Install Calico for the kubeadm lab

Calico provides Pod networking and NetworkPolicy enforcement. The kubeadm lab uses Pod CIDR 10.244.0.0/16, so configure Calico's IP pool to match that range.

> Always use the Calico version and installation method recommended by the current official compatibility documentation. The commands below show the manifest-based learning flow; review the downloaded manifest before applying it.

## 1. Download a versioned manifest
```bash
export CALICO_VERSION=<supported-calico-version>
curl -O "https://raw.githubusercontent.com/projectcalico/calico/${CALICO_VERSION}/manifests/calico.yaml"
```

## 2. Configure the Pod CIDR
Open calico.yaml and find the CALICO_IPV4POOL_CIDR environment variable in the calico-node DaemonSet. Set its value to:
```text
10.244.0.0/16
```
If the variable is absent in the selected release's manifest, follow that release's official installation guide to configure the IPPool using its supported method. Do not assume defaults match your kubeadm Pod CIDR.

## 3. Apply and verify
```bash
kubectl apply -f calico.yaml
kubectl get pods -n kube-system -w
kubectl get nodes -o wide
```

Wait for Calico components and all nodes to become Ready.

## 4. Verify network policy capability
Create two test Pods and test connectivity. Then create a NetworkPolicy and verify that the policy is enforced. See [NetworkPolicies](../08-Advanced/Network-Policies.md).

## Troubleshooting
```bash
kubectl get pods -n kube-system
kubectl describe pod -n kube-system <calico-pod>
kubectl logs -n kube-system <calico-node-pod>
kubectl get events -A --sort-by=.lastTimestamp
```

Official documentation: https://docs.tigera.io/calico/latest/getting-started/kubernetes/
