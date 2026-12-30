# Prepare Ubuntu nodes for kubeadm

Run on **all three nodes**. Set the matching hostname on each VM:
```bash
sudo hostnamectl set-hostname k8s-master
# Worker 1: k8s-worker1
# Worker 2: k8s-worker2
```

Add these entries to /etc/hosts on all nodes if your LAN DNS does not already resolve them:
```text
192.168.0.10 k8s-master
192.168.0.11 k8s-worker1
192.168.0.12 k8s-worker2
```

## 1. Update and install prerequisites
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl ca-certificates gpg apt-transport-https chrony
sudo systemctl enable --now chrony
timedatectl
```

## 2. Disable swap for this baseline
```bash
sudo swapoff -a
free -h
```
Comment out the swap entry in /etc/fstab so it does not return after reboot. Do not remove unrelated mount entries. Kubernetes can support swap under explicit configuration in some versions, but this course uses the conventional disabled-swap setup.

## 3. Load kernel modules
```bash
cat <<'EOF' | sudo tee /etc/modules-load.d/k8s.conf
overlay
br_netfilter
EOF
sudo modprobe overlay
sudo modprobe br_netfilter
```

## 4. Configure sysctls
```bash
cat <<'EOF' | sudo tee /etc/sysctl.d/99-kubernetes-cri.conf
net.bridge.bridge-nf-call-iptables = 1
net.bridge.bridge-nf-call-ip6tables = 1
net.ipv4.ip_forward = 1
EOF
sudo sysctl --system
sysctl net.ipv4.ip_forward
```
Expected: `net.ipv4.ip_forward = 1`.

## 5. Check connectivity and runtime
```bash
ping -c 3 192.168.0.10
ping -c 3 192.168.0.11
ping -c 3 192.168.0.12
getent hosts k8s-master k8s-worker1 k8s-worker2
```

Install containerd using the current Ubuntu/runtime guide. Ensure its CRI plugin is enabled and the cgroup driver is systemd:
```bash
sudo systemctl enable --now containerd
sudo systemctl status containerd --no-pager
sudo crictl info
```

## Troubleshooting
- Wrong hostname resolution: correct DNS or /etc/hosts.
- crictl fails: inspect containerd, CRI plugin and socket.
- Nodes cannot ping: inspect Proxmox bridge, VLAN, subnet and firewall.
