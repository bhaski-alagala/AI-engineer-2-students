# Deployments

A Deployment manages ReplicaSets and keeps the requested number of application Pods running. It supports rolling updates and rollbacks.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - name: nginx
          image: nginx:1.27
          ports:
            - containerPort: 80
          resources:
            requests:
              cpu: 100m
              memory: 64Mi
            limits:
              cpu: 500m
              memory: 256Mi
```

```bash
kubectl apply -f deployment.yaml
kubectl get deployments,replicasets,pods -o wide
kubectl scale deployment nginx --replicas=5
kubectl set image deployment/nginx nginx=nginx:1.28
kubectl rollout status deployment/nginx
kubectl rollout history deployment/nginx
kubectl rollout undo deployment/nginx
```

## Exercise
Delete one Pod managed by the Deployment and watch the controller replace it. Scale from three replicas to five.
