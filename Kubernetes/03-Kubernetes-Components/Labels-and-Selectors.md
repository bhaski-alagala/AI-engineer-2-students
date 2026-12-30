# Labels and selectors

Labels are key/value metadata. Selectors identify groups of objects. Deployments and Services rely on correct label matching.

```bash
kubectl get pods --show-labels
kubectl label pod <pod-name> environment=dev
kubectl get pods -l environment=dev
kubectl get pods -l 'environment in (dev,test)'
```

A Service selector must match Pod labels. Otherwise the Service has no endpoints.

## Exercise
Intentionally change a Service selector so it does not match. Inspect EndpointSlices and fix the labels.
