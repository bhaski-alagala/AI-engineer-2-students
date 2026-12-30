# Install Kubernetes with kubeadm (main lab)

This guide uses containerd. Install packages on all three nodes; initialise only k8s-master.

> Kubernetes apt repositories are version-specific. The commands use v1.38 as an example based on the current official documentation at the time this guide was prepared. Verify the supported stable minor release before class and use the same minor on all nodes.

## 1. Install kubelet, kubeadm and kubectl on every node
```bash
K8S_MINOR="v1.38"
sudo mkdir -p -m 755 /etc/apt/keyrings
curl -fsSL "https://pkgs.k8s.io/core:/stable:/$K8S_MINOR/deb/Release.key" | sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/$K8S_MINOR/deb/ /" | sudo tee /etc/apt/sources.list.d/kubernetes.list
sudo apt update
sudo apt install -y kubelet kubeadm kubectl
sudo apt-mark hold kubelet kubeadm kubectl
sudo systemctl enable --now kubelet
```

## 2. Configure containerd on every node
```bash
sudo mkdir -p /etc/containerd
containerd config default | sudo tee /etc/containerd/config.toml >/dev/null
sudo sed -i 's/SystemdCgroup = false/SystemdCgroup = true/' /etc/containerd/config.toml
sudo systemctl restart containerd
sudo systemctl status containerd --no-pager
```
Confirm the CRI plugin is enabled and the kubelet/runtime cgroup configuration is compatible.

## 3. Initialise control plane (k8s-master only)

The example Pod CIDR is 10.244.0.0/16. Configure the chosen CNI to use exactly this range. Ensure it does not overlap LAN/VPN routes.

```bash
sudo kubeadm init --apiserver-advertise-address=192.168.0.10 --pod-network-cidr=10.244.0.0/16
```

Save the join command securely. It contains a bootstrap token; never commit it to Git.

Configure kubectl for the current administrator:
```bash
mkdir -p "$HOME/.kube"
sudo cp -i /etc/kubernetes/admin.conf "$HOME/.kube/config"
sudo chown "$(id -u):$(id -g)" "$HOME/.kube/config"
kubectl get nodes
```

## 4. Install one CNI plugin

A Pod network is required before the cluster becomes fully Ready. Choose one CNI and follow its official install guide. For the first lab use Calico and configure its IP pool as 10.244.0.0/16, or choose another CNI configured to match the kubeadm Pod CIDR.

Do not install multiple primary CNIs into the same cluster. See [CNI and networking](../04-Networking/CNI-and-Networking-Model.md).

## 5. Join the workers

On k8s-worker1 and k8s-worker2, run the exact join command printed by kubeadm init. It resembles:
```bash
sudo kubeadm join 192.168.0.10:6443 --token <TOKEN> --discovery-token-ca-cert-hash sha256:<HASH>
```
Generate a fresh command on the control plane if required:
```bash
kubeadm token create --print-join-command
```

## 6. Verify
```bash
kubectl get nodes -o wide
kubectl get pods -A
kubectl cluster-info
sudo kubeadm certs check-expiration
```
All three nodes should eventually become Ready.

## Firewall
Common kubeadm ports include TCP 6443 (API server), TCP 2379-2380 (etcd), TCP 10250 (kubelet API) and TCP 10257/10259 (control-plane components, normally scoped to control-plane/local access). CNI plugins may need additional ports/protocols. Use the selected CNI's official port matrix and restrict access to trusted nodes.

## Production habits
Protect admin.conf and CA private keys. Plan etcd and application-data backups. Follow supported version-skew and upgrade procedures. This one-control-plane cluster is not HA.

## Troubleshooting
```bash
sudo systemctl status kubelet containerd --no-pager
sudo journalctl -u kubelet -n 100 --no-pager
sudo crictl ps -a
kubectl describe node k8s-master
kubectl get events -A --sort-by=.lastTimestamp
```
