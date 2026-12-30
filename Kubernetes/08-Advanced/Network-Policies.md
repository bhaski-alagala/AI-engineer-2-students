# NetworkPolicies

NetworkPolicy defines rules for Pod ingress and egress. Enforcement requires a network plugin that supports NetworkPolicy.

Default-deny ingress example:
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-ingress
  namespace: training
spec:
  podSelector: {}
  policyTypes:
    - Ingress
```

Add explicit allow rules after testing. A default-deny policy can break DNS, monitoring or application dependencies if required flows are not allowed.

## Exercise
Deploy two Pods, test connectivity, apply a deny policy, then add a narrow allow rule.

Reference: https://kubernetes.io/docs/concepts/services-networking/network-policies/
