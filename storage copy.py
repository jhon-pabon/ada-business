# storage.py
import json
import os
import time
from pathlib import Path
from datetime import datetime, date, timedelta
from uuid import uuid4

DATA_DIR = Path(__file__).parent / "data"
APPTS_FILE = DATA_DIR / "appointments.json"


def _ensure_files():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not APPTS_FILE.exists():
        APPTS_FILE.write_text("[]", encoding="utf-8")


def load_appointments() -> list[dict]:
    _ensure_files()
    try:
        return json.loads(APPTS_FILE.read_text(encoding="utf-8") or "[]")
    except Exception:
        # si se corrompe, no rompe el programa
        return []


def save_appointments(items: list[dict]) -> None:
    _ensure_files()
    APPTS_FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def add_appointment(payload: dict) -> None:
    """
    payload esperado:
      {
        "title": str,
        "start": "YYYY-MM-DDTHH:MM:SS",
        "end": "YYYY-MM-DDTHH:MM:SS",
        "status": "Programada" | "Completada" | "Cancelada",
        "notes": str
      }
    """
    items = load_appointments()
    # id simple por timestamp
    payload = dict(payload)
    payload["id"] = payload.get("id") or f"appt_{int(datetime.now().timestamp()*1000)}"
    items.append(payload)
    save_appointments(items)

# =========================================
# ACTUALIZAR ESTADO DE CITA
# =========================================
def update_appointment_status(appt_id: str, new_status: str) -> None:
    items = load_appointments()
    changed = False

    for appt in items:
        if appt.get("id") == appt_id:
            appt["status"] = new_status
            changed = True
            break

    if changed:
        save_appointments(items)


# =========================================
# BORRAR CITA
# =========================================
def delete_appointment(appt_id: str) -> None:
    items = load_appointments()
    items = [a for a in items if a.get("id") != appt_id]
    save_appointments(items)

from datetime import datetime

def _safe_str(x):
    return "" if x is None else str(x)

def clients_map_by_id():
    clients = load_clients()
    out = {}
    for c in clients:
        cid = _safe_str(c.get("id", "")).strip()
        if cid:
            out[cid] = c
    return out

def client_name_by_id(cid: str) -> str:
    cid = _safe_str(cid).strip()
    if not cid:
        return ""
    cm = clients_map_by_id()
    c = cm.get(cid, {})
    return _safe_str(c.get("name", "")).strip()

def next_appointments(n: int = 3):
    items = load_appointments()
    now = datetime.now()
    future = []
    for a in items:
        s = _safe_str(a.get("start", "")).strip()
        try:
            dt = datetime.fromisoformat(s)
        except Exception:
            continue
        if dt >= now:
            future.append(a)
    future.sort(key=lambda x: _safe_str(x.get("start", "")))
    return future[:max(0, int(n))]

def build_calendar_events():
    """
    Devuelve lista de eventos para FullCalendar.
    Incluye nombre del cliente si existe client_id.
    """
    items = load_appointments()
    out = []
    for a in items:
        title = _safe_str(a.get("title", "Cita")).strip() or "Cita"
        start = _safe_str(a.get("start", "")).strip()
        end = _safe_str(a.get("end", "")).strip()
        appt_id = _safe_str(a.get("id", "")).strip()
        status = _safe_str(a.get("status", "Programada")).strip()
        client_id = _safe_str(a.get("client_id", "")).strip()
        cname = client_name_by_id(client_id)

        show_title = title
        if cname:
            show_title = f"{title} · {cname}"

        out.append({
            "id": appt_id,
            "title": show_title,
            "start": start,
            "end": end,
            "extendedProps": {
                "status": status,
                "notes": _safe_str(a.get("notes", "")).strip(),
                "client_id": client_id,
                "client_name": cname,
            }
        })
    return out    

def appointments_for_day(day: date) -> list[dict]:
    items = load_appointments()
    out = []
    for a in items:
        try:
            d = datetime.fromisoformat(a["start"]).date()
            if d == day:
                out.append(a)
        except Exception:
            pass
    # orden por hora
    out.sort(key=lambda x: x.get("start", ""))
    return out

def delete_appointment(appt_id):
    appt_id = str(appt_id).strip()
    items = load_appointments()

    new_items = [
        x for x in items
        if str(x.get("id", "")).strip() != appt_id
    ]

    if len(new_items) != len(items):
        save_appointments(new_items)
        return True

    return False


def update_appointment_status(appt_id, new_status):
    appt_id = str(appt_id).strip()
    items = load_appointments()

    for x in items:
        if str(x.get("id", "")).strip() == appt_id:
            x["status"] = str(new_status).strip()
            save_appointments(items)
            return True

    return False


def appointments_for_day(day_iso: str) -> list[dict]:
    """Devuelve citas del día YYYY-MM-DD basado en start."""
    items = load_appointments()
    out = []
    for x in items:
        start = str(x.get("start", ""))
        if start[:10] == day_iso:
            out.append(x)
    out.sort(key=lambda a: str(a.get("start", "")))
    return out

import os, json, time

CLIENTS_FILE = os.path.join("data", "clients.json")

def _ensure_data_dir():
    os.makedirs("data", exist_ok=True)

def load_clients() -> list[dict]:
    _ensure_data_dir()
    if not os.path.exists(CLIENTS_FILE):
        with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)
        return []
    with open(CLIENTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
    

def save_clients(items: list[dict]) -> None:
    _ensure_data_dir()
    with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

def create_client(name: str, email: str, phone: str, city: str, notes: str) -> dict:
    items = load_clients()
    cid = f"cli_{int(time.time()*1000)}"
    client = {
        "id": cid,
        "name": (name or "").strip(),
        "email": (email or "").strip(),
        "phone": (phone or "").strip(),
        "city": (city or "").strip(),
        "notes": (notes or "").strip(),
        "created_at": int(time.time()),
    }
    items.append(client)
    save_clients(items)
    return client

def update_client_notes(client_id: str, new_notes: str) -> bool:
    items = load_clients()
    updated = False
    for c in items:
        if c.get("id") == client_id:
            c["notes"] = (new_notes or "").strip()
            updated = True
            break
    if updated:
        save_clients(items)
    return updated

# =========================
# CLIENTS (JSON)
# =========================
import os, json, time

CLIENTS_FILE = os.path.join("data", "clients.json") if os.path.isdir("data") else "clients.json"

def load_clients() -> list[dict]:
    try:
        if not os.path.exists(CLIENTS_FILE):
            return []
        with open(CLIENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception:
        return []

def save_clients(items: list[dict]) -> None:
    os.makedirs(os.path.dirname(CLIENTS_FILE), exist_ok=True) if os.path.dirname(CLIENTS_FILE) else None
    with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

def _norm(s: str) -> str:
    return (s or "").strip().lower()

def find_client_duplicate(name: str, email: str, phone: str, city: str) -> dict | None:
    name_n = _norm(name)
    email_n = _norm(email)
    phone_n = _norm(phone)
    city_n = _norm(city)

    for c in load_clients():
        if email_n and _norm(c.get("email", "")) == email_n:
            return c
        if phone_n and _norm(c.get("phone", "")) == phone_n:
            return c
        # fallback suave
        if name_n and city_n and _norm(c.get("name", "")) == name_n and _norm(c.get("city", "")) == city_n:
            return c
    return None

def add_client(payload: dict) -> dict:
    items = load_clients()

    name = str(payload.get("name", "")).strip()
    email = str(payload.get("email", "")).strip()
    phone = str(payload.get("phone", "")).strip()
    city = str(payload.get("city", "")).strip()
    notes = str(payload.get("notes", "")).strip()

    dup = find_client_duplicate(name, email, phone, city)
    if dup:
        return dup

    new_item = {
        "id": payload.get("id") or f"cli_{int(time.time()*1000)}",
        "name": name,
        "email": email,
        "phone": phone,
        "city": city,
        "notes": notes,
        "created_at": payload.get("created_at") or time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    items.append(new_item)
    save_clients(items)
    return new_item



