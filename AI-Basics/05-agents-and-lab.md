# 🤖 Chapter 5: Home lab and your first agent

> **New words:** **MCP** = Model Context Protocol · **VM** = Virtual Machine · **vCPU** = Virtual Central Processing Unit · **GPU** = Graphics Processing Unit

## 5.1 VM or CT?
| | 🖥️ VM | 📦 CT (LXC) |
|---|---|---|
| Kernel | Its own | Shares the Proxmox host's |
| Separation | Stronger | Lighter |
| Best here | Docker and agents | A small web page |

**Use a VM** for this course.

## 5.2 Spec table (suggested starting points)
| Setup | vCPU | RAM | Disk | OS | Use |
|---|---|---|---|---|---|
| ⭐ Student VM | 2 | 4 GB | 40 GB | Ubuntu Server 24.04 | Chapters 4–6 with a remote model |
| Class VM | 4 | 8–16 GB | 80 GB | Ubuntu Server 24.04 | Shared services |
| Local model VM | 8 | 16–32 GB | 100 GB+ | Ubuntu Server 24.04 | Small local models (slow without GPU) |
| Whiteboard CT | 1 | 512 MB | 8 GB | Debian | nginx only |

Network: bridge `vmbr0`, VirtIO, a reserved IP. Do not expose the lab to the internet.

## 5.3 Create the VM
1. Upload the Ubuntu ISO to Proxmox storage.
2. **Create VM**, enter the Student VM values, enable **QEMU Guest Agent**.
3. Install Ubuntu with **OpenSSH server**.
4. Inside the VM: `sudo apt update && sudo apt install -y qemu-guest-agent python3-venv git`
5. Install Docker using the [Docker course](../docker-for-ai-students/). Take a snapshot.

## 5.4 First agent: `agent.py`
Run it in the Chapter 4 environment. The model may only *choose* a safe tool; our code runs it.
```python
import shutil, datetime
from tinyai import TinyAI

TOOLS = {
    "disk": lambda: f"{shutil.disk_usage('/').free / 1e9:.1f} GB free",
    "time": lambda: datetime.datetime.now().isoformat(),
}
ai = TinyAI()
msgs = [{"role": "system", "content":
         "Reply with exactly one of: TOOL disk, TOOL time, or FINAL <answer>."},
        {"role": "user", "content": input("Goal: ")}]
for step in range(5):                      # step limit = safety
    reply = ai.chat(msgs).strip()
    if reply.startswith("FINAL"):
        print(reply[5:].strip()); break
    name = reply.removeprefix("TOOL").strip()
    result = TOOLS[name]() if name in TOOLS else "unknown tool"
    print("🛠️", name, "→", result)
    msgs += [{"role": "assistant", "content": reply},
             {"role": "user", "content": "Tool result: " + result}]
else:
    print("Stopped at the step limit.")
```
## 5.5 First MCP server: `server.py`
```bash
pip install "mcp[cli]<2"
```
```python
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("classroom")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

mcp.run()
```
Test with `mcp dev server.py` (needs Node.js).

---
<p align="center"><sub>Prepared by Bhaskar</sub></p>
