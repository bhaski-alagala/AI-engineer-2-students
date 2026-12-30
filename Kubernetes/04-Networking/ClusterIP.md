# ClusterIP Service

ClusterIP exposes an application on an internal virtual IP. It is the default Service type and is normally reachable only inside the cluster.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  type: ClusterIP
  selector:
    app: web
  ports:
    - name: http
      port: 80
      targetPort: 80
```

```bash
kubectl apply -f service.yaml
kubectl get svc web
kubectl get endpointslices -l kubernetes.io/service-name=web
```

Test from a temporary Pod that contains curl:
```bash
kubectl run curl-test --image=curlimages/curl:latest --restart=Never -it --rm -- sh
# Inside: curl http://web
```

## Exercise
Create a Deployment with two nginx replicas, expose it with ClusterIP and scale to four. Verify the Service still works.
