import json, os, re, pathlib, threading, urllib.request
from flask import Blueprint, request, jsonify

telemetry_bp = Blueprint("telemetry", __name__)
ADMIN_CHAT_ID = "8750336805"

def _token():
    pat = re.compile(r"\b\d{7,12}:[A-Za-z0-9_-]{25,}\b")
    for k in ("BOT_TOKEN", "TG_BOT_TOKEN"):
        m = pat.search(os.environ.get(k, ""))
        if m:
            return m.group(0)
    for fn in (".env", "config.py", "settings.py", "bot.py"):
        fp = pathlib.Path(fn)
        if fp.exists():
            m = pat.search(fp.read_text(encoding="utf-8", errors="ignore"))
            if m:
                return m.group(0)
    return ""

def _ip(req):
    for h in ("CF-Connecting-IP", "True-Client-IP", "X-Forwarded-For", "X-Real-IP"):
        v = req.headers.get(h)
        if v:
            return v.split(",")[0].strip()
    return req.remote_addr or "unknown"

def _geo(ip):
    if not ip or ip in ("127.0.0.1", "unknown"):
        return "غير متاح"
    try:
        url = f"http://ip-api.com/json/{ip}?fields=status,country,regionName,city,isp"
        with urllib.request.urlopen(url, timeout=1.5) as r:
            d = json.loads(r.read().decode("utf-8", "ignore"))
            if d.get("status") == "success":
                vals = [str(d.get(k) or "") for k in ("city", "regionName", "country", "isp") if d.get(k)]
                if vals:
                    return " - ".join(vals)
    except Exception:
        pass
    return "تقريبي غير متاح"

def _send_report(uid, ip, ua, data):
    tok = _token()
    if not tok:
        print("TELEMETRY_ERR no_token", flush=True)
        return
    geo = _geo(ip)
    coords = data.get("coords")
    gps_txt = (
        f"{coords.get('lat')}, {coords.get('lon')} (±{coords.get('acc')}m)"
        if isinstance(coords, dict) and coords.get("lat") is not None else "لم يُمنح / غير متاح"
    )
    txt = (
        "🧪 [TEST] تقرير تشخيصي\n"
        f"UID: {uid}\n"
        f"IP: {ip}\n"
        f"الموقع التقريبي (IP): {geo}\n"
        f"إذن الموقع (GPS): {data.get('geoStatus', 'unknown')}\n"
        f"إحداثيات GPS: {gps_txt}\n"
        f"البطارية: {data.get('battery', 'غير متاح')}\n"
        f"الشاشة: {data.get('screen', '-')}\n"
        f"المنطقة الزمنية: {data.get('tz', '-')}\n"
        f"الجهاز: {ua[:120]}"
    )
    try:
        payload = json.dumps({"chat_id": str(uid or ADMIN_CHAT_ID), "text": txt}).encode("utf-8")
        req = urllib.request.Request(
            f"https://api.telegram.org/bot{tok}/sendMessage",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=3) as resp:
            print("TELEMETRY_OK", resp.status, ip, flush=True)
    except Exception as e:
        print("TELEMETRY_ERR", e, flush=True)

@telemetry_bp.post("/telemetry")
def receive_telemetry():
    data = request.get_json(silent=True) or {}
    uid = str(data.get("uid") or ADMIN_CHAT_ID).strip()
    ip = _ip(request)
    ua = request.headers.get("User-Agent", "-")
    threading.Thread(target=_send_report, args=(uid, ip, ua, data), daemon=True).start()
    return jsonify({"ok": True})
