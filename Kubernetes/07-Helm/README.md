# 07 — Helm

Helm is a package manager for Kubernetes. A chart packages templates, default values and metadata. A release is an installed instance of a chart.

```bash
helm version
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update
helm search repo nginx
helm show values <repo/chart>
helm install my-release <repo/chart> -n training --create-namespace
helm list -A
helm history my-release -n training
helm rollback my-release 1 -n training
helm uninstall my-release -n training
```

Review chart provenance, versions, images, security settings and resource requirements before installing. Do not blindly install charts into a shared cluster.

## Student lab
1. Install a simple web chart in a dedicated namespace.
2. Override a value with values.yaml.
3. Inspect rendered resources using helm template.
4. Upgrade and roll back the release.

Official docs: https://helm.sh/docs/
