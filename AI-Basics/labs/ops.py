"""Labs 12, 13 and 15: read-only helpers for administrators."""
import os, re, shutil, socket, urllib.request

def disk(path="/"):
    u = shutil.disk_usage(path)
    pct = round(u.used * 100 / u.total)
    return f"{'WARNING' if pct >= 80 else 'OK'}: {path} is {pct}% full, {u.free / 1e9:.1f} GB free"

def redact(text):
    text = re.sub(r"(?i)(password|passwd|token|secret|api[_-]?key)(\s*[=:]\s*)\S+", r"\1\2[HIDDEN]", text)
    return re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "[IP]", text)

def status():
    load = f"load {os.getloadavg()[0]:.2f}" if hasattr(os, "getloadavg") else "load not available"
    return f"{socket.gethostname()}: {disk()}; {load}"

if __name__ == "__main__":          # Lab 15: report, and alert if a topic is set
    report = status()
    print(report)
    if topic := os.environ.get("NTFY_TOPIC"):
        msg = "Disk warning on lab VM" if "WARNING" in report else "Lab VM check: OK"
        urllib.request.urlopen(urllib.request.Request("https://ntfy.sh/" + topic, msg.encode()), timeout=30).close()
