import time

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import Base, PROJECT_ROOT, SessionLocal, engine
from app.models import Server, WebLink
from app.proxmox_api import (
    PROXMOX_HOST,
    PROXMOX_PORTAL_VMID,
    PROXMOX_POWER_ACTIONS_ENABLED,
    get_lxc_ip,
    get_lxc_ip_map,
    get_lxc_status,
    proxmox_is_configured,
    shutdown_lxc,
    start_lxc,
)

app = FastAPI(title="AI Home Lab Control Center")
Base.metadata.create_all(bind=engine)

app.mount(
    "/static",
    StaticFiles(directory=str(PROJECT_ROOT / "static")),
    name="static",
)
templates = Jinja2Templates(directory=str(PROJECT_ROOT / "templates"))


def _get_server_or_404(db, server_id):
    server = db.query(Server).filter(Server.id == server_id).first()
    if server is None:
        raise HTTPException(status_code=404, detail="Server not found")
    return server


@app.get("/")
def home(request: Request):
    db = SessionLocal()
    try:
        servers = db.query(Server).order_by(Server.vmid.asc()).all()
        try:
            proxmox_lxcs = get_lxc_status()
        except Exception as exc:
            print(f"Proxmox status unavailable: {exc}")
            proxmox_lxcs = []

        proxmox_map = {int(item["vmid"]): item for item in proxmox_lxcs}
        live_ips = {}
        if proxmox_is_configured():
            for server in servers:
                live_ips[server.vmid] = get_lxc_ip(server.vmid)

        running = sum(
            1 for server in servers
            if proxmox_map.get(server.vmid, {}).get("status") == "running"
        )
        stopped = sum(
            1 for server in servers
            if proxmox_map.get(server.vmid, {}).get("status") == "stopped"
        )
        maintenance = sum(1 for server in servers if server.status == "Maintenance")

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "servers": servers,
                "proxmox_map": proxmox_map,
                "total_servers": len(servers),
                "running_servers": running,
                "stopped_servers": stopped,
                "maintenance_servers": maintenance,
                "live_ips": live_ips,
                "proxmox_configured": proxmox_is_configured(),
                "power_actions_enabled": (
                    PROXMOX_POWER_ACTIONS_ENABLED and proxmox_is_configured()
                ),
            },
        )
    finally:
        db.close()


@app.get("/add-server")
def add_server_page(request: Request):
    return templates.TemplateResponse(request=request, name="add_server.html", context={})


@app.post("/add-server")
def add_server(
    vmid: int = Form(...),
    hostname: str = Form(...),
    ip_address: str = Form(...),
    role: str = Form(...),
    status: str = Form(...),
):
    db = SessionLocal()
    try:
        if db.query(Server).filter(Server.vmid == vmid).first():
            raise HTTPException(status_code=409, detail="That VMID is already registered")
        db.add(Server(
            vmid=vmid, hostname=hostname, ip_address=ip_address,
            role=role, status=status,
        ))
        db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/", status_code=303)


@app.get("/edit-server/{server_id}")
def edit_server_page(server_id: int, request: Request):
    db = SessionLocal()
    try:
        server = _get_server_or_404(db, server_id)
        return templates.TemplateResponse(
            request=request, name="edit_server.html", context={"server": server}
        )
    finally:
        db.close()


@app.post("/edit-server/{server_id}")
def edit_server(
    server_id: int,
    vmid: int = Form(...),
    hostname: str = Form(...),
    ip_address: str = Form(...),
    role: str = Form(...),
    status: str = Form(...),
):
    db = SessionLocal()
    try:
        server = _get_server_or_404(db, server_id)
        duplicate = db.query(Server).filter(
            Server.vmid == vmid, Server.id != server_id
        ).first()
        if duplicate:
            raise HTTPException(status_code=409, detail="That VMID is already registered")
        server.vmid, server.hostname = vmid, hostname
        server.ip_address, server.role, server.status = ip_address, role, status
        db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/", status_code=303)


@app.post("/delete-server/{server_id}")
def delete_server(server_id: int):
    db = SessionLocal()
    try:
        server = _get_server_or_404(db, server_id)
        db.delete(server)
        db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/", status_code=303)


@app.get("/weblinks")
def web_links(request: Request):
    db = SessionLocal()
    try:
        links = db.query(WebLink).order_by(WebLink.name.asc()).all()
        try:
            live_ip_map = get_lxc_ip_map() if proxmox_is_configured() else {}
        except Exception as exc:
            print(f"Unable to retrieve Proxmox IP addresses: {exc}")
            live_ip_map = {}

        dynamic_links = []
        for link in links:
            dynamic_ip_url = None
            if link.name.strip().lower() == "proxmox" and PROXMOX_HOST:
                dynamic_ip_url = f"https://{PROXMOX_HOST}:8006"
            elif link.vmid and link.port and link.protocol:
                current_ip = live_ip_map.get(link.vmid)
                if current_ip:
                    dynamic_ip_url = f"{link.protocol}://{current_ip}:{link.port}"

            dynamic_links.append({
                "id": link.id,
                "name": link.name,
                "url": link.url,
                "category": link.category,
                "description": link.description,
                "dynamic_ip_url": dynamic_ip_url,
            })

        return templates.TemplateResponse(
            request=request, name="weblinks.html", context={"links": dynamic_links}
        )
    finally:
        db.close()


@app.get("/add-weblink")
def add_weblink_page(request: Request):
    return templates.TemplateResponse(request=request, name="add_weblink.html", context={})


@app.post("/add-weblink")
def add_weblink(
    name: str = Form(...),
    url: str = Form(...),
    category: str = Form(...),
    description: str = Form(...),
    vmid: int = Form(None),
    protocol: str = Form("http"),
    port: int = Form(None),
):
    db = SessionLocal()
    try:
        db.add(WebLink(
            name=name, url=url, category=category, description=description,
            vmid=vmid, protocol=protocol, port=port,
        ))
        db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/weblinks", status_code=303)


@app.get("/edit-weblink/{link_id}")
def edit_weblink_page(link_id: int, request: Request):
    db = SessionLocal()
    try:
        link = db.query(WebLink).filter(WebLink.id == link_id).first()
        if link is None:
            raise HTTPException(status_code=404, detail="Web link not found")
        return templates.TemplateResponse(
            request=request, name="edit_weblink.html", context={"link": link}
        )
    finally:
        db.close()


@app.post("/edit-weblink/{link_id}")
def edit_weblink(
    link_id: int,
    name: str = Form(...),
    url: str = Form(...),
    category: str = Form(...),
    description: str = Form(...),
    vmid: int = Form(None),
    protocol: str = Form("http"),
    port: int = Form(None),
):
    db = SessionLocal()
    try:
        link = db.query(WebLink).filter(WebLink.id == link_id).first()
        if link is None:
            raise HTTPException(status_code=404, detail="Web link not found")
        link.name, link.url = name, url
        link.category, link.description = category, description
        link.vmid, link.protocol, link.port = vmid, protocol, port
        db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/weblinks", status_code=303)


@app.post("/delete-weblink/{link_id}")
def delete_weblink(link_id: int):
    db = SessionLocal()
    try:
        link = db.query(WebLink).filter(WebLink.id == link_id).first()
        if link is None:
            raise HTTPException(status_code=404, detail="Web link not found")
        db.delete(link)
        db.commit()
    finally:
        db.close()
    return RedirectResponse(url="/weblinks", status_code=303)


@app.get("/confirm-infrastructure/{action}")
def confirm_infrastructure(action: str, request: Request):
    if action not in {"start", "shutdown"}:
        return RedirectResponse(url="/", status_code=303)
    if not PROXMOX_POWER_ACTIONS_ENABLED or not proxmox_is_configured():
        raise HTTPException(
            status_code=403,
            detail="Proxmox power actions are disabled. An administrator must configure "
                   "Proxmox and set ENABLE_PROXMOX_POWER_ACTIONS=true.",
        )
    db = SessionLocal()
    try:
        query = db.query(Server)
        if PROXMOX_PORTAL_VMID:
            query = query.filter(Server.vmid != PROXMOX_PORTAL_VMID)
        servers = query.order_by(Server.vmid.asc()).all()
        return templates.TemplateResponse(
            request=request,
            name="confirm_infrastructure.html",
            context={"action": action, "servers": servers},
        )
    finally:
        db.close()


@app.post("/infrastructure/{action}")
def infrastructure_action(action: str):
    if action not in {"start", "shutdown"}:
        return RedirectResponse(url="/", status_code=303)
    if not PROXMOX_POWER_ACTIONS_ENABLED:
        raise HTTPException(
            status_code=403,
            detail="Proxmox power actions are disabled. An administrator must set "
                   "ENABLE_PROXMOX_POWER_ACTIONS=true in .env.",
        )
    if not proxmox_is_configured():
        raise HTTPException(
            status_code=503,
            detail="Configure Proxmox credentials in .env before using infrastructure controls.",
        )

    db = SessionLocal()
    try:
        query = db.query(Server)
        if PROXMOX_PORTAL_VMID:
            query = query.filter(Server.vmid != PROXMOX_PORTAL_VMID)
        servers = query.order_by(Server.vmid.asc()).all()
        ordered_servers = servers if action == "start" else list(reversed(servers))

        for server in ordered_servers:
            try:
                if action == "start":
                    start_lxc(server.vmid)
                else:
                    shutdown_lxc(server.vmid)
                time.sleep(3)
            except Exception as exc:
                print(f"Failed to {action} VMID {server.vmid}: {exc}")
    finally:
        db.close()

    return RedirectResponse(url="/", status_code=303)


@app.get("/health")
def health():
    return {"status": "ok"}
