import os
import warnings

import requests
from dotenv import load_dotenv
from urllib3.exceptions import InsecureRequestWarning

from app.database import PROJECT_ROOT

load_dotenv(PROJECT_ROOT / ".env")
PROXMOX_HOST = os.getenv("PROXMOX_HOST", "").strip()
PROXMOX_NODE = os.getenv("PROXMOX_NODE", "pve").strip()
PROXMOX_USER = os.getenv("PROXMOX_USER", "").strip()
PROXMOX_TOKEN_NAME = os.getenv("PROXMOX_TOKEN_NAME", "").strip()
PROXMOX_TOKEN_SECRET = os.getenv("PROXMOX_TOKEN_SECRET", "").strip()
PROXMOX_VERIFY_SSL = os.getenv("PROXMOX_VERIFY_SSL", "false").lower() in {"1", "true", "yes"}
PROXMOX_PORTAL_VMID = int(os.getenv("PROXMOX_PORTAL_VMID", "0") or "0")

# Student-safe default: Proxmox power operations must be explicitly enabled.
PROXMOX_POWER_ACTIONS_ENABLED = (
    os.getenv("ENABLE_PROXMOX_POWER_ACTIONS", "false").lower()
    in {"1", "true", "yes"}
)

if not PROXMOX_VERIFY_SSL:
    warnings.filterwarnings("ignore", category=InsecureRequestWarning)


def proxmox_is_configured():
    return all((PROXMOX_HOST, PROXMOX_USER, PROXMOX_TOKEN_NAME, PROXMOX_TOKEN_SECRET))


def _request(method, path):
    if not proxmox_is_configured():
        raise RuntimeError("Proxmox is not configured. Set credentials in .env.")
    url = f"https://{PROXMOX_HOST}:8006/api2/json{path}"
    headers = {
        "Authorization":
            f"PVEAPIToken={PROXMOX_USER}!{PROXMOX_TOKEN_NAME}={PROXMOX_TOKEN_SECRET}"
    }
    response = requests.request(
        method, url, headers=headers, verify=PROXMOX_VERIFY_SSL, timeout=10
    )
    response.raise_for_status()
    return response.json().get("data")


def get_lxc_status():
    if not proxmox_is_configured():
        return []
    return _request("GET", f"/nodes/{PROXMOX_NODE}/lxc") or []


def get_lxc_ip(vmid):
    if not proxmox_is_configured():
        return None
    try:
        interfaces = _request(
            "GET", f"/nodes/{PROXMOX_NODE}/lxc/{vmid}/interfaces"
        ) or []
        for interface in interfaces:
            address = interface.get("inet")
            if address and not address.startswith("127.") and "/" in address:
                return address.split("/", 1)[0]
    except requests.RequestException:
        return None
    return None


def get_lxc_ip_map():
    return {
        int(item["vmid"]): get_lxc_ip(int(item["vmid"]))
        for item in get_lxc_status()
    }


def _require_power_actions_enabled():
    if not PROXMOX_POWER_ACTIONS_ENABLED:
        raise PermissionError(
            "Proxmox power actions are disabled. Set "
            "ENABLE_PROXMOX_POWER_ACTIONS=true in .env to enable them."
        )


def start_lxc(vmid):
    _require_power_actions_enabled()
    return _request("POST", f"/nodes/{PROXMOX_NODE}/lxc/{vmid}/status/start")


def shutdown_lxc(vmid):
    _require_power_actions_enabled()
    return _request("POST", f"/nodes/{PROXMOX_NODE}/lxc/{vmid}/status/shutdown")
