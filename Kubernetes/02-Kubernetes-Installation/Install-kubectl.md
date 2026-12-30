# Install and configure kubectl

kubectl is the CLI client for the Kubernetes API. It can run on a control-plane node or a trusted administrator workstation.

## Verify
```bash
kubectl version --client
kubectl config get-contexts
kubectl cluster-info
kubectl get nodes -o wide
```

## Configure a workstation
Prefer a dedicated user identity and least-privilege kubeconfig. The admin kubeconfig copied from /etc/kubernetes/admin.conf grants powerful cluster-admin access; do not distribute it to every student.

```bash
chmod 600 ~/.kube/config
kubectl config current-context
kubectl config view --minify
```

Treat kubeconfig as a password. Do not paste it into chat, commit it or attach it to a public issue.

## Useful commands
```bash
kubectl get nodes
kubectl get namespaces
kubectl get pods -A
kubectl get deployments -A
kubectl get services -A
kubectl describe node k8s-worker1
kubectl explain deployment.spec
kubectl api-resources
```

## Exercise
Use kubectl explain and api-resources. Explain why a kubeconfig file is sensitive.
