# 12 — Backup and recovery

A Kubernetes backup plan must consider more than YAML files.

## What needs protection?
- etcd: Kubernetes API objects and cluster state.
- Application data: databases, uploaded files and persistent volumes.
- Manifests/configuration: source-controlled desired state.
- PKI and credentials: protected separately with strict access.
- Proxmox VM backups: useful infrastructure recovery layer, not a substitute for application-consistent backups.

## etcd snapshot reference (stacked etcd kubeadm lab)

Use the etcd version, endpoint and certificates from your cluster. Verify paths and syntax against the installed etcd release before running:
```bash
sudo ETCDCTL_API=3 etcdctl \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/healthcheck-client.crt \
  --key=/etc/kubernetes/pki/etcd/healthcheck-client.key \
  snapshot save /secure-backup/etcd-snapshot.db
```

Store backups outside the node and encrypt them. Protect backup credentials.

## Student checklist
- [ ] Automated etcd backup.
- [ ] Application database backup.
- [ ] Persistent volume backup.
- [ ] Off-node/off-host copy.
- [ ] Restore test completed.
- [ ] Recovery time and recovery point objectives documented.

Practice restore only in a disposable cluster. Reference: https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/
