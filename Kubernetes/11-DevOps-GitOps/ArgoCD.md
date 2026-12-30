# Argo CD

Argo CD is a declarative GitOps continuous-delivery tool for Kubernetes. It watches a Git repository and compares desired manifests with live cluster resources.

Concepts:
- Application: connects a Git source to a destination cluster/namespace.
- Sync: applies desired state.
- Health: reports resource health.
- Drift: difference between Git and live resources.
- Rollback: normally done by reverting Git to a known-good commit and syncing.

Install using the current official guide. Expose the UI only through a trusted internal route or VPN and use individual accounts/RBAC.

Official docs: https://argo-cd.readthedocs.io/

## Exercise
Deploy a simple web app from Git. Change replicas in Git, sync and observe the cluster.
