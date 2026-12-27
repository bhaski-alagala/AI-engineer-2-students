import time

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import Base, PROJECT_ROOT, SessionLocal, engine
from app.models import Server, WebLink
from app.proxmox_api import (
    PROXMOX_HOST, PROXMOX_PORTAL_VMID, get_lxc_ip, get_lxc_ip_map,
    get_lxc_status, proxmox_is_configured, shutdown_lxc, start_lxc,
)

app = FastAPI(title="AI Home Lab Control Center")
Base.metadata.create_all(bind=engine)
app.mount("/static", StaticFiles(directory=str(PROJECT_ROOT / "static")), name="static")
templates = Jinja2Templates(directory=str(PROJECT_ROOT / "templates"))


def server_or_404(db, server_id):
    item = db.query(Server).filter(Server.id == server_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Server not found")
    return item


@app.get("/")
def home(request: Request):
    db = SessionLocal()
    try:
        servers = db.query(Server).order_by(Server.vmid).all()
        try:
            live = get_lxc_status()
        except Exception as exc:
            print(f"Proxmox status unavailable: {exc}")
            live = []
        proxmox_map = {int(item["vmid"]): item for item in live}
        live_ips = {}
        if proxmox_is_configured():
            for server in servers:
                live_ips[server.vmid] = get_lxc_ip(server.vmid)
        return templates.TemplateResponse(request=request, name="index.html", context={
            "servers": servers, "proxmox_map": proxmox_map, "live_ips": live_ips,
            "total_servers": len(servers),
            "running_servers": sum(1 for s in servers if proxmox_map.get(s.vmid, {}).get("status") == "running"),
            "stopped_servers": sum(1 for s in servers if proxmox_map.get(s.vmid, {}).get("status") == "stopped"),
            "maintenance_servers": sum(1 for s in servers if s.status == "Maintenance"),
            "proxmox_configured": proxmox_is_configured(),
        })
    finally:
        db.close()


@app.get("/add-server")
def add_server_page(request: Request):
    return templates.TemplateResponse(request=request, name="add_server.html", context={})


@app.post("/add-server")
def add_server(vmid: int = Form(...), hostname: str = Form(...), ip_address: str = Form(...),
               role: str = Form(...), status: str = Form(...)):
    db = SessionLocal()
    try:
        if db.query(Server).filter(Server.vmid == vmid).first():
            raise HTTPException(status_code=409, detail="VMID already exists")
        db.add(Server(vmid=vmid, hostname=hostname, ip_address=ip_address, role=role, status=status))
        db.commit()
    finally:
        db.close()
    return RedirectResponse("/", status_code=303)


@app.get("/edit-server/{server_id}")
def edit_server_page(server_id: int, request: Request):
    db = SessionLocal()
    try:
        item = server_or_404(db, server_id)
        return templates.TemplateResponse(request=request, name="edit_server.html", context={"server": item})
    finally:
        db.close()


@app.post("/edit-server/{server_id}")
def edit_server(server_id: int, vmid: int = Form(...), hostname: str = Form(...),
                ip_address: str = Form(...), role: str = Form(...), status: str = Form(...)):
    db = SessionLocal()
    try:
        item = server_or_404(db, server_id)
        duplicate = db.query(Server).filter(Server.vmid == vmid, Server.id != server_id).first()
        if duplicate:
            raise HTTPException(status_code=409, detail="VMID already exists")
        item.vmid, item.hostname, item.ip_address, item.role, item.status = vmid, hostname, ip_address, role, status
        db.commit()
    finally:
        db.close()
    return RedirectResponse("/", status_code=303)


@app.post("/delete-server/{server_id}")
def delete_server(server_id: int):
    db = SessionLocal()
    try:
        db.delete(server_or_404(db, server_id))
        db.commit()
    finally:
        db.close()
    return RedirectResponse("/", status_code=303)


@app.get("/weblinks")
def web_links(request: Request):
    db = SessionLocal()
    try:
        links = db.query(WebLink).order_by(WebLink.name).all()
        try:
            ip_map = get_lxc_ip_map() if proxmox_is_configured() else {}
        except Exception as exc:
            print(f"Proxmox IP lookup failed: {exc}")
            ip_map = {}
        display_links = []
        for link in links:
            dynamic = None
            if link.name.strip().lower() == "proxmox" and PROXMOX_HOST:
                dynamic = f"https://{PROXMOX_HOST}:8006"
            elif link.vmid and link.port and link.protocol and ip_map.get(link.vmid):
                dynamic = f"{link.protocol}://{ip_map[link.vmid]}:{link.port}"
            display_links.append({"id": link.id, "name": link.name, "url": link.url,
                                  "category": link.category, "description": link.description,
                                  "dynamic_ip_url": dynamic})
        return templates.TemplateResponse(request=request, name="weblinks.html", context={"links": display_links})
    finally:
        db.close()


@app.get("/add-weblink")
def add_weblink_page(request: Request):
    return templates.TemplateResponse(request=request, name="add_weblink.html", context={})


@app.post("/add-weblink")
def add_weblink(name: str = Form(...), url: str = Form(...), category: str = Form(...),
                description: str = Form(...), vmid: int = Form(None),
                protocol: str = Form("http"), port: int = Form(None)):
    db = SessionLocal()
    try:
        db.add(WebLink(name=name, url=url, category=category, description=description,
                       vmid=vmid, protocol=protocol, port=port))
        db.commit()
    finally:
        db.close()
    return RedirectResponse("/weblinks", status_code=303)


@app.get("/edit-weblink/{link_id}")
def edit_weblink_page(link_id: int, request: Request):
    db = SessionLocal()
    try:
        link = db.query(WebLink).filter(WebLink.id == link_id).first()
        if link is None:
            raise HTTPException(status_code=404, detail="Web link not found")
        return templates.TemplateResponse(request=request, name="edit_weblink.html", context={"link": link})
    finally:
        db.close()


@app.post("/edit-weblink/{link_id}")
def edit_weblink(link_id: int, name: str = Form(...), url: str = Form(...),
                 category: str = Form(...), description: str = Form(...),
                 vmid: int = Form(None), protocol: str = Form("http"), port: int = Form(None)):
    db = SessionLocal()
    try:
        link = db.query(WebLink).filter(WebLink.id == link_id).first()
        if link is None:
            raise HTTPException(status_code=404, detail="Web link not found")
        link.name, link.url, link.category, link.description = name, url, category, description
        link.vmid, link.protocol, link.port = vmid, protocol, port
        db.commit()
    finally:
        db.close()
    return RedirectResponse("/weblinks", status_code=303)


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
    return RedirectResponse("/weblinks", status_code=303)


@app.get("/confirm-infrastructure/{action}")
def confirm_infrastructure(action: str, request: Request):
    if action not in {"start", "shutdown"}:
        return RedirectResponse("/", status_code=303)
    db = SessionLocal()
    try:
        query = db.query(Server)
        if PROXMOX_PORTAL_VMID:
            query = query.filter(Server.vmid != PROXMOX_PORTAL_VMID)
        servers = query.order_by(Server.vmid).all()
        return templates.TemplateResponse(request=request, name="confirm_infrastructure.html",
                                          context={"action": action, "servers": servers})
    finally:
        db.close()


@app.post("/infrastructure/{action}")
def infrastructure_action(action: str):
    if action not in {"start", "shutdown"}:
        return RedirectResponse("/", status_code=303)
    if not proxmox_is_configured():
        raise HTTPException(status_code=503, detail="Configure Proxmox in .env before using power controls.")
    db = SessionLocal()
    try:
        query = db.query(Server)
        if PROXMOX_PORTAL_VMID:
            query = query.filter(Server.vmid != PROXMOX_PORTAL_VMID)
        servers = query.order_by(Server.vmid).all()
        for server in (servers if action == "start" else list(reversed(servers))):
            try:
                start_lxc(server.vmid) if action == "start" else shutdown_lxc(server.vmid)
                time.sleep(3)
            except Exception as exc:
                print(f"Failed to {action} CTID {server.vmid}: {exc}")
    finally:
        db.close()
    return RedirectResponse("/", status_code=303)


@app.get("/health")
def health():
    return {"status": "ok"}
