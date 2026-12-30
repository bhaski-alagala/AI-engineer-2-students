# Namespaces

Namespaces logically separate namespaced resources in one cluster. They help organise teams, environments and student exercises, but are not a complete security boundary.

```bash
kubectl get namespaces
kubectl create namespace student-a
kubectl run web --image=nginx:1.27 -n student-a
kubectl get pods -n student-a
kubectl config set-context --current --namespace=student-a
kubectl delete namespace student-a
```

Combine namespaces with RBAC, ResourceQuotas, LimitRanges and NetworkPolicies in a shared classroom cluster.

## Exercise
Create dev and test namespaces. Deploy one nginx Pod in each and compare.
