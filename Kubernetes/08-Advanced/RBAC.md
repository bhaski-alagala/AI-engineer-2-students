# RBAC — Role-Based Access Control

RBAC controls who can perform which actions on Kubernetes API resources.

- Role: permissions within one namespace.
- ClusterRole: permissions across the cluster or for cluster-scoped resources.
- RoleBinding: grants a Role/ClusterRole within one namespace.
- ClusterRoleBinding: grants a ClusterRole cluster-wide.

Example read-only Role:
```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: student-a
rules:
  - apiGroups: [""]
    resources: ["pods", "services", "configmaps"]
    verbs: ["get", "list", "watch"]
```

```bash
kubectl auth can-i list pods -n student-a
kubectl auth can-i create deployments -n student-a --as=student-a
```

Never give every student cluster-admin. Use individual identities, namespace-scoped roles and periodic access reviews.

## Exercise
Create a namespace and read-only RoleBinding for a test identity. Verify allowed and denied actions.
