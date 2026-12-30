# Pods

A Pod is the smallest deployable Kubernetes object. It contains one or more containers that share a network namespace and can share mounted storage.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx-demo
  labels:
    app: nginx-demo
spec:
  containers:
    - name: nginx
      image: nginx:1.27
      ports:
        - name: http
          containerPort: 80
```

Apply and inspect:
```bash
kubectl apply -f pod.yaml
kubectl get pod nginx-demo -o wide
kubectl describe pod nginx-demo
kubectl logs nginx-demo
kubectl delete pod nginx-demo
```

A directly created Pod has no controller to recreate it after deletion. Real applications usually use a Deployment or another workload controller.

## Exercise
Create a Pod, inspect its IP and node, delete it, and explain why it does not return.
