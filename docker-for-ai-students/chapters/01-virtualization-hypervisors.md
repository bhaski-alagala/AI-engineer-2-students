# Chapter 01 — Before Docker: Virtualization and Hypervisors

**Week 1 · Saturday · Beginner level**

## 1.1 The computer inside the computer

Imagine a large apartment building. The building is a physical computer. Each apartment is a virtual machine (VM). Every apartment can have its own operating system, memory, disk, and applications.

Virtualization lets one physical computer behave like several separate computers.

```mermaid
flowchart TB
  H[Physical server: CPU, RAM, disks, NICs]
  HV[Hypervisor]
  H --> HV
  HV --> V1[VM 1: Ubuntu]
  HV --> V2[VM 2: Rocky Linux]
  HV --> V3[VM 3: Windows]
```

## 1.2 What is a hypervisor?

A **hypervisor** is software (or firmware-supported software) that creates and manages virtual machines. It shares physical hardware between VMs and keeps their virtual hardware separate.

### Two common types

| Type | Simple explanation | Examples |
|---|---|---|
| Type 1 (bare-metal) | Runs directly on the server hardware. | Proxmox VE, VMware ESXi, Microsoft Hyper-V in its hypervisor role, Xen |
| Type 2 (hosted) | Runs as an application on top of a normal host operating system. | Oracle VirtualBox, VMware Workstation, VMware Fusion |

A note for accuracy: product architectures and deployment modes can vary. Hyper-V is commonly described as a Type 1 hypervisor even when users interact with Windows as the management partition.

```mermaid
flowchart TB
  subgraph T1["Type 1 — bare metal"]
    HW1[Physical hardware] --> HV1[Hypervisor] --> VM1[VMs]
  end
  subgraph T2["Type 2 — hosted"]
    HW2[Physical hardware] --> OS2[Host operating system] --> HV2[Virtualization app] --> VM2[VMs]
  end
```

## 1.3 What is Proxmox VE?

Proxmox Virtual Environment is a platform used to manage virtual machines and Linux containers from a web interface. In this course, Proxmox will host our Ubuntu Docker VM.

Do not confuse these layers:

- Proxmox VE: manages the physical server and virtual machines.
- Ubuntu Server: the operating system inside our VM.
- Docker Engine: runs containers inside Ubuntu.
- Container: runs one application process or service in an isolated environment.

```mermaid
flowchart TB
  A[Physical server] --> B[Proxmox VE]
  B --> C[Ubuntu VM]
  C --> D[Linux kernel + Docker Engine]
  D --> E[Container: web app]
  D --> F[Container: database]
```

## 1.4 VM versus container

A VM normally has its own guest operating system and virtual kernel. A Linux container shares the host Linux kernel while isolating processes, filesystems, networking, and other resources.

| VM | Container |
|---|---|
| Virtual hardware and guest OS | Isolated process environment using host kernel |
| Usually heavier | Usually lighter |
| Strong separate OS boundary | Different isolation model; not a replacement for every VM security boundary |
| Good for different operating systems and kernel requirements | Good for packaging and running application services consistently |

```mermaid
flowchart TB
  subgraph VM["Virtual machine"]
    VH[Virtual hardware] --> GOS[Guest OS + kernel] --> APP1[Application]
  end
  subgraph CT["Container"]
    HOST[Host OS kernel] --> ENG[Container runtime] --> APP2[Isolated app process]
  end
```

## 1.5 Build the course VM in Proxmox

### Recommended VM settings

| Proxmox setting | Value |
|---|---|
| VM ID | Choose an unused ID |
| Name | `docker-ai-lab` |
| OS ISO | Ubuntu Server 24.04 LTS |
| Guest type | Linux |
| Machine | q35 (or your supported standard) |
| BIOS | SeaBIOS or OVMF, consistently with the selected install |
| SCSI controller | VirtIO SCSI single |
| Disk | 64 GiB, SCSI, discard enabled if supported by storage |
| CPU | 4 cores, type `host` |
| Memory | 8192 MiB; disable ballooning for predictable lab results |
| Network device | VirtIO (paravirtualized), bridge `vmbr0` |
| QEMU Guest Agent | Enable in VM options |

Optional: add a second 100 GiB virtual disk for Docker image/model data. It is fine to begin with one disk and practise volume mounts first.

### Click-by-click build

1. Sign in to the Proxmox web interface.
2. Select the node that has enough free resources.
3. Upload or select the Ubuntu Server 24.04 ISO in local ISO storage.
4. Select **Create VM**.
5. Enter name `docker-ai-lab`; choose the ISO.
6. Set the system firmware/machine consistently. Use the VirtIO SCSI controller.
7. Create the 64 GiB SCSI disk on the intended storage pool.
8. Set 4 CPU cores and 8192 MiB RAM.
9. Add a VirtIO network adapter on the LAN bridge (commonly `vmbr0`).
10. Review and finish. Start the VM and open its console.
11. Install Ubuntu Server. Create a named admin user and enable OpenSSH server.
12. Reboot, remove/eject the ISO, and boot from the virtual disk.
13. In Proxmox VM options, enable QEMU Guest Agent. Inside Ubuntu, install it:
    
    ```bash
    sudo apt update
    sudo apt install -y qemu-guest-agent
    sudo systemctl enable --now qemu-guest-agent
    ```

### Verify inside Ubuntu

```bash
hostnamectl
lsb_release -a
lscpu
free -h
lsblk
ip -br address
ip route
```

Write down the VM's IP address. Use your own LAN address plan; do not copy an example IP from a screenshot.

### Snapshot checkpoint

After Ubuntu updates and SSH are working, shut down cleanly and take a Proxmox snapshot named `ubuntu-clean-before-docker`. A snapshot is a recovery point, not a backup. Keep independent backups for important data.

## 1.6 Important vocabulary

- **Physical host:** the real machine.
- **Guest:** the VM's operating system.
- **vCPU:** a virtual CPU presented to a VM.
- **RAM:** working memory.
- **Virtual disk:** storage presented to a VM.
- **Bridge:** a virtual network connection between interfaces.
- **Snapshot:** a point-in-time state that can help roll back a VM.

## 1.7 Student activity

Draw the layers from physical Proxmox server to an app running in a Docker container. Label each layer. Then explain why we install Docker inside Ubuntu rather than installing it on the Proxmox host for this class.

## 1.8 Review

1. What job does a hypervisor do?
2. Name one Type 1 and one Type 2 example.
3. Is Proxmox the same thing as Docker?
4. What is the guest OS in our lab?
5. Why do we take a clean snapshot before installing Docker?

**Checkpoint:** the VM boots, has network access, SSH works, and its CPU/RAM/disk settings match the lab plan.
