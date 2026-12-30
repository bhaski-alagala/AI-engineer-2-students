# Certificate inspection and renewal with kubeadm

Kubeadm manages many cluster certificates and provides commands to inspect expiry and renew them.

## Inspect expiry
```bash
sudo kubeadm certs check-expiration
```

## Renew
Read the official procedure and take a verified backup before changing certificates:
```bash
sudo kubeadm certs renew all
```

Depending on which certificates were renewed, control-plane static Pods may need restarting and kubeconfig copies may need updating. In a replicated control plane, follow the procedure on every control-plane node.

Important distinctions:
- The Kubernetes CA certificate/private key are not renewed by the ordinary leaf-certificate renewal command.
- External CA setups have different responsibilities.
- ServiceAccount signing keys are not X.509 certificates.
- Kubelet client certificate rotation is a separate mechanism.
- K3s certificate commands and paths differ from kubeadm.

## Exercise
Run expiry check and record certificate names and remaining validity. Do not renew a shared cluster during class without a maintenance window.

Official guide: https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/
