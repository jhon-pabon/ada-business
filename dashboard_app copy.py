import streamlit as st
from datetime import datetime, date, timedelta
from streamlit_calendar import calendar
import storage
from datetime import datetime, date, timedelta, time

# =========================================================
# 0) CONFIG ÚNICA
# =========================================================
APP_NAME = "ADA Business"

st.set_page_config(
        page_title=APP_NAME,
        page_icon="🧠",
        layout="wide",
        initial_sidebar_state="expanded",
)

# =========================================================
# 1) MAPA ÚNICO DE DISEÑO
# =========================================================
LAYOUT = {
    "main_cols": [2.25, 1.00], # [zona izquierda, panel derecho]
    "calendar_height": 420, # alto del calendario (compacto)
    "gap": "large",
    "kpi_count": 4,
}

# =========================================================
# 2) TEMA ÚNICO
# =========================================================
THEME = {
    "bg": "#F5F7FB",
    "panel_bg": "#FFFFFF",
    "text": "#0F172A",
    "muted": "#64748B",
    "border": "rgba(15,23,42,0.06)",
    "shadow": "0 14px 34px rgba(2,6,23,0.06)",
    "sidebar_grad_1": "#F3F8FF",
    "sidebar_grad_2": "#EAF1FF",
    "brand_blue_1": "#1E88E5",
    "brand_blue_2": "#1565C0",
    "brand_blue_3": "#0D47A1",
    "ok": "#10B981",
    "warn": "#F59E0B",
}

# =========================================================
# 3) CSS CENTRAL
# =========================================================
def inject_css():
    css = f"""
    <style>
    .block-container {{padding-top: 1.2rem; padding-bottom: 2rem;}}
    header {{visibility: hidden;}}
    html, body, [class*="css"] {{font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, Arial;}}
    body {{background:{THEME['bg']};}}

    section[data-testid="stSidebar"] > div {{
      background: linear-gradient(180deg, {THEME['sidebar_grad_1']} 0%, {THEME['sidebar_grad_2']} 55%, #E7EEFF 100%);
      border-right: 1px solid {THEME['border']};
    }}

    .ada-brand {{
      display:flex; align-items:center; gap:10px;
      padding: 14px 10px; margin-top: 4px;
    }}
    .ada-logo {{
      width:36px; height:36px; border-radius:10px;
      background: radial-gradient(circle at 30% 30%, {THEME['brand_blue_1']} 0%, {THEME['brand_blue_2']} 55%, {THEME['brand_blue_3']} 100%);
      box-shadow: 0 6px 18px rgba(21,101,192,0.25);
    }}
    .ada-brand .name {{font-weight: 900; letter-spacing: 0.4px; font-size: 18px; color:{THEME['text']};}}
    .ada-brand .tag {{font-size: 12px; color:{THEME['muted']}; margin-top:-2px;}}

    .topbar {{
      display:flex; align-items:center; justify-content:space-between;
      padding: 8px 14px; border-radius: 14px;
      background: #F7FAFF;
      border: 1px solid {THEME['border']};
      box-shadow: 0 10px 30px rgba(2,6,23,0.06);
      margin-bottom: 14px;
    }}
    .topbar .title {{font-size: 20px; font-weight: 900; color:{THEME['text']};}}
    .topbar .icons {{display:flex; align-items:center; gap:10px; color:{THEME['muted']};}}
    .pill {{
      padding: 6px 10px; border-radius: 999px;
      background: #FFFFFF; border:1px solid rgba(15,23,42,0.08);
      font-size: 12px;
    }}

    .kpi-wrap {{
      display:grid; grid-template-columns: repeat({LAYOUT['kpi_count']}, 1fr);
      gap: 14px; margin-bottom: 14px;
    }}
    .kpi {{
      background: {THEME['panel_bg']};
      border-radius: 16px;
      border: 1px solid {THEME['border']};
      box-shadow: {THEME['shadow']};
      padding: 14px 14px;
      min-height: 84px;
      display:flex; align-items:center; justify-content:space-between;
    }}
    .kpi .label {{font-size: 12px; color:{THEME['muted']}; font-weight:700;}}
    .kpi .value {{font-size: 22px; color:{THEME['text']}; font-weight:900; line-height:1;}}
    .kpi .hint {{font-size: 12px; color:{THEME['ok']}; font-weight:800;}}
    .kpi .badge {{
      width:40px; height:40px; border-radius: 14px;
      display:flex; align-items:center; justify-content:center;
      background: linear-gradient(135deg, rgba(30,136,229,0.12), rgba(124,58,237,0.10));
      border:1px solid rgba(30,136,229,0.18);
    }}

    .panel {{
      background:{THEME['panel_bg']};
      border-radius: 16px;
      border: 1px solid {THEME['border']};
      box-shadow: {THEME['shadow']};
      padding: 12px 12px;
    }}

    .section-title {{
      font-size: 13px; font-weight: 900; color:{THEME['text']};
      display:flex; align-items:center; gap:8px;
      margin: 4px 0 10px 4px;
    }}
    .subtle {{font-size: 12px; color:{THEME['muted']};}}

    .fc {{font-size: 12px;}}
    .fc .fc-toolbar-title {{font-size: 16px; font-weight: 900; color:{THEME['text']};}}

    .appt-item{{
      padding:10px 10px; border-radius: 14px;
      border: 1px solid {THEME['border']};
      background: #F8FBFF;
      margin-bottom:10px;
    }}
    .appt-item .t{{font-weight:900; color:{THEME['text']}; font-size:13px;}}
    .appt-item .m{{font-size:12px; color:{THEME['muted']};}}

    .tag-ok{{
      display:inline-block; padding:4px 8px; border-radius:999px;
      font-size:11px; font-weight:900;
      background: rgba(16,185,129,0.12);
      border: 1px solid rgba(16,185,129,0.25);
      color:#059669;
    }}
    .tag-warn{{
      display:inline-block; padding:4px 8px; border-radius:999px;
      font-size:11px; font-weight:900;
      background: rgba(245,158,11,0.12);
      border: 1px solid rgba(245,158,11,0.25);
      color:#B45309;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# =========================================================
# 4) DATOS DEMO (mañana lo conectamos a tus citas reales)
# =========================================================
def get_events():
    today = date.today()
    return [
        {
            "title": "Reunión – Propuesta",
            "start": datetime(today.year, today.month, today.day, 11, 0).isoformat(),
            "end": datetime(today.year, today.month, today.day, 11, 30).isoformat(),
            "color": "#3B82F6",
        },
        {
            "title": "Llamada – Seguimiento",
            "start": (datetime.now() + timedelta(days=2)).replace(hour=15, minute=0, second=0, microsecond=0).isoformat(),
            "end": (datetime.now() + timedelta(days=2)).replace(hour=15, minute=20, second=0, microsecond=0).isoformat(),
            "color": "#F59E0B",
        },
        {
            "title": "Cierre – Firma",
            "start": (datetime.now() + timedelta(days=5)).replace(hour=10, minute=0, second=0, microsecond=0).isoformat(),
            "end": (datetime.now() + timedelta(days=5)).replace(hour=10, minute=45, second=0, microsecond=0).isoformat(),
            "color": "#10B981",
        },
    ]

def iso_date(iso_str: str) -> date:
    return datetime.fromisoformat(iso_str).date()

# =========================================================
# 5) BLOQUES UI
# =========================================================
def ui_sidebar() -> str:
    with st.sidebar:
        st.markdown(
            """
            <div class="ada-brand">
              <div class="ada-logo"></div>
              <div>
                <div class="name">ADA</div>
                <div class="tag">Business</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        menu = st.radio(
            " ",
            ["Dashboard", "Clients", "Agenda", "Reports"],
            index=0,
            key="sidebar_menu_unique",
        )
        return menu

def ui_topbar(title: str):
    st.markdown(
        f"""
        <div class="topbar">
          <div class="title">{title}</div>
          <div class="icons">
            <div class="pill">🔎</div>
            <div class="pill">✉️</div>
            <div class="pill">🔔</div>
            <div class="pill">👤</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

def ui_kpis():
    st.markdown(
        """
        <div class="kpi-wrap">
          <div class="kpi">
            <div>
              <div class="label">Nuevos Clients</div>
              <div class="value">28</div>
              <div class="hint">+9%</div>
            </div>
            <div class="badge">👥</div>
          </div>
          <div class="kpi">
            <div>
              <div class="label">Appointments today</div>
              <div class="value">21</div>
              <div class="hint">+1.9%</div>
            </div>
            <div class="badge">📅</div>
          </div>
          <div class="kpi">
            <div>
              <div class="label">Follow-ups</div>
              <div class="value">12</div>
              <div class="hint">OK</div>
            </div>
            <div class="badge">✅</div>
          </div>
          <div class="kpi">
            <div>
              <div class="label">New messages</div>
              <div class="value">5,294</div>
              <div class="hint">+0.5%</div>
            </div>
            <div class="badge">💬</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

from datetime import date

def ui_calendar(events, default_day: date) -> date:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📅 Calendrier Appointments</div>', unsafe_allow_html=True)

    options = {
        "initialView": "dayGridMonth",
        "headerToolbar": {
            "left": "prev,next today",
            "center": "title",
            "right": "dayGridMonth,timeGridWeek,timeGridDay",
        },
        "selectable": True,
        "height": LAYOUT["calendar_height"],
        "dayMaxEvents": True,
        # importante: que FullCalendar trabaje en local
        "timeZone": "local",

        "navLinks": True,
        "navLinkDayClick": "timeGridDay",
    }

    # 🔹 marcar días con citas (solo visual)
    days_with_appts = sorted({e["start"][:10] for e in events if e.get("start")})

    bg_events = [
        {
            "start": d,
            "end": d,
            "display": "background",
            "backgroundColor": "#E6F4EA",
        }
        for d in days_with_appts
    ]

    events_for_calendar = bg_events + events

    state = calendar(
        events=events_for_calendar,
        options=options,
        key="main_calendar_unique",
    )

    st.markdown("</div>", unsafe_allow_html=True)

    selected = default_day

    # 1) click en un día
    if state and state.get("dateClick"):
        dc = state["dateClick"]
        raw = dc.get("dateStr") or dc.get("date") or ""
        selected = date.fromisoformat(str(raw)[:10])

    # 2) selección (arrastrar)
    elif state and state.get("select"):
        sel = state["select"]
        raw = sel.get("startStr") or sel.get("start") or ""
        selected = date.fromisoformat(str(raw)[:10])

    return selected

def ui_day_panel(events, selected_day: date):
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📌 Citas del día</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="subtitle">Día seleccionado: <b>{selected_day.strftime("%d/%m/%Y")}</b></div>',
        unsafe_allow_html=True
    )
    st.markdown('<div style="height:10px"></div>', unsafe_allow_html=True)

    # 1) Cargar citas reales desde JSON usando storage
    day_iso = selected_day.isoformat()
    day_items = storage.appointments_for_day(day_iso)

    # 2) Mostrar lista del día + botones (completar / borrar)
    if not day_items:
        st.info("No hay citas para este día (todavía).")
    else:
        for i, appt in enumerate(day_items):
            appt_id = str(appt.get("id") or f"{selected_day.isoformat()}_{i}")
            title = str(appt.get("title", "Cita"))
            start = str(appt.get("start", ""))[11:16]
            end = str(appt.get("end", ""))[11:16]
            status = str(appt.get("status", "Programada"))
            notes = str(appt.get("notes", "")).strip()

            st.markdown(
                f"""
                <div class="appt-item">
                  <div class="t">{title}</div>
                  <div class="m">🕒 {start} - {end}</div>
                  <div style="margin-top:6px;">
                    <span class="tag-ok">{status}</span>
                  </div>
                  {f'<div class="m" style="margin-top:6px;">📝 {notes}</div>' if notes else ''}
                </div>
                """,
                unsafe_allow_html=True
            )

            c1, c2 = st.columns([1, 1])
            with c1:
                if st.button("✅ Completada", key=f"done_{appt_id}"):
                    storage.update_appointment_status(appt_id, "Completada")
                    st.rerun()
            with c2:
                if st.button("🗑 Borrar", key=f"del_{appt_id}"):
                    storage.delete_appointment(appt_id)
                    st.success("Cita eliminada.")
                    st.rerun()

    # =========================
    # 3) Formulario Nueva cita
    # =========================
    with st.form("new_appt_form"):
        title = st.text_input("Título", value="Reunión")
        start_time = st.time_input("Hora inicio", value=time(10, 0))
        duration_min = st.number_input(
            "Duración (min)",
            min_value=5,
            max_value=480,
            value=30,
            step=5
        )
        status = st.selectbox(
            "Estado",
            ["Programada", "Pospuesta", "Completada"]
        )
        note = st.text_area("Nota (opcional)", value="")

        # -------- CLIENTE --------
        clients = storage.load_clients()

        client_map = {
            c.get("id", ""): c.get("name", "(sin nombre)").strip()
            for c in clients
        }

        client_ids = [""] + list(client_map.keys())

        client_id = st.selectbox(
            "Cliente",
            client_ids,
            format_func=lambda cid: "Sin cliente" if cid == "" else client_map.get(cid, "Cliente")
        )

        ok = st.form_submit_button("Guardar cita")

    # =========================
    # Guardado real
    # =========================
    if ok:
        start_dt = datetime.combine(selected_day, start_time)
        end_dt = start_dt + timedelta(minutes=int(duration_min))

        payload = {
            "title": (title or "Cita").strip(),
            "start": start_dt.isoformat(),
            "end": end_dt.isoformat(),
            "status": status,
            "notes": (note or "").strip(),
            "client_id": client_id,
            "client_name": client_map.get(client_id, "")
        }

        storage.add_appointment(payload)
        st.success("✅ Cita guardada.")
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 6) PÁGINAS
# =========================================================
def page_dashboard():
    ui_topbar("Vue d'ensemble")

    # =========================
    # DATOS REALES DASHBOARD
    # =========================
    appointments = storage.load_appointments()
    clients = storage.load_clients()

    today = date.today().isoformat()

    # Acciones pendientes
    pending_actions = 0
    for a in appointments:
        status = a.get("status", "")
        start = a.get("start", "")[:10]

        if status == "Programada" and start < today:
            pending_actions += 1
        elif status == "Pospuesta":
            pending_actions += 1
        elif start == today and status != "Completada":
            pending_actions += 1

    # Estado general
    if pending_actions == 0:
        global_status = "🟢 Todo bajo control"
    elif pending_actions <= 3:
        global_status = "🟡 Atención requerida"
    else:
        global_status = "🔴 Requiere acción"

    citas_hoy = len([a for a in appointments if a.get("start", "")[:10] == today])
    clientes_activos = len({a.get("client_id") for a in appointments if a.get("client_id")})

    # =========================
    # UI REAL (SIMPLE)
    # =========================
    st.markdown("### 📊 Estado general")
    st.write(global_status)

    st.markdown("### ⚠️ Acciones pendientes")
    st.write(pending_actions)

    st.markdown("### 📅 Citas hoy")
    st.write(citas_hoy)

    st.markdown("### 👥 Clientes activos")
    st.write(clientes_activos)

    st.markdown("---")

    # =========================
    # PRÓXIMAS 3 CITAS (REALES)
    # =========================
    now_dt = datetime.now()

    upcoming = []
    for a in appointments:
        try:
            dt = datetime.fromisoformat(a.get("start", ""))
        except:
            continue
        if dt >= now_dt and a.get("status") != "Completada":
            upcoming.append((dt, a))

    upcoming.sort(key=lambda x: x[0])
    upcoming = upcoming[:3]

    st.markdown("### ⏭️ Próximas 3 citas")
    if not upcoming:
        st.info("No hay próximas citas.")
    else:
        for dt, a in upcoming:
            title = a.get("title", "Cita")
            status = a.get("status", "Programada")
            client_id = a.get("client_id", "")

            client_name = ""
            if client_id:
                for c in clients:
                    if c.get("id") == client_id:
                        client_name = c.get("name", "")
                        break

            label_client = f" — 👤 {client_name}" if client_name else ""
            st.write(f"• **{dt.strftime('%Y-%m-%d %H:%M')}** — {title}{label_client} ({status})")

    # =========================
    # CALENDARIO + PANEL
    # =========================
    events = storage.build_calendar_events()
    left, right = st.columns(LAYOUT["main_cols"], gap=LAYOUT["gap"])

    with left:
        ui_calendar(events, date.today())

    with right:
        selected_day = st.date_input("📅 Elegir día", value=date.today())
        ui_day_panel(events, selected_day)

def page_clients():
    ui_topbar("Clients")

    # Forzar carga DB
    storage.load_clients()
    st.write("✅ Clients DB lista")

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    # BUSCADOR
    st.markdown("### 🔍 Buscar cliente")
    search = st.text_input("Buscar por nombre, email, teléfono, ciudad o nota")

    st.markdown("---")

    # NUEVO CLIENTE
    st.markdown("### ➕ Nuevo cliente")

    st.session_state.setdefault("client_saved", False)

    with st.form("new_client_form"):
        name = st.text_input("Nombre")
        email = st.text_input("Email")
        phone = st.text_input("Teléfono")
        city = st.text_input("Ciudad / Localización")
        notes = st.text_area("Notas")

        submitted = st.form_submit_button("Guardar cliente")

    if submitted:
        if st.session_state.get("client_saved"):
            st.warning("Cliente ya guardado")
        elif not name.strip():
            st.error("Nombre es obligatorio")
        else:
            storage.create_client(name, email, phone, city, notes)
            st.session_state["client_saved"] = True
            st.success("✅ Cliente guardado")
            st.rerun()

    st.markdown("---")
    st.markdown("### 📋 Clientes")

    clients = storage.load_clients()

    # filtro por buscador (cualquier campo)
    q = (search or "").strip().lower()
    if q:
        def _match(c):
            text = " ".join([
                str(c.get("name", "")),
                str(c.get("email", "")),
                str(c.get("phone", "")),
                str(c.get("city", "")),
                str(c.get("notes", "")),
            ]).lower()
            return q in text
        clients = [c for c in clients if _match(c)]

    if not clients:
        st.info("No hay clientes (o no coincide la búsqueda).")
    else:
        # selector simple (clic)
        labels = [f"{c.get('name','(sin nombre)')} — {c.get('phone','')}" for c in clients]
        idx = st.selectbox(
            "Selecciona un cliente",
            range(len(clients)),
            format_func=lambda i: labels[i],
            key="client_idx"
        )
        selected_client = clients[idx]

        st.markdown("### 👤 Ficha del cliente")

        st.write("**Nombre:**", selected_client.get("name", ""))
        st.write("**Email:**", selected_client.get("email", ""))
        st.write("**Teléfono:**", selected_client.get("phone", ""))
        st.write("**Ciudad:**", selected_client.get("city", ""))

        # ===== NOTAS EDITABLES =====
        st.markdown("### 📝 Notas del cliente")

        new_notes = st.text_area(
            "Notas",
            value=selected_client.get("notes", ""),
            height=120,
            key="client_notes_box"
        )

        if st.button("Guardar notas", key="save_notes_btn"):
            storage.update_client_notes(selected_client.get("id", ""), new_notes)
            st.success("✅ Notas actualizadas")
            st.rerun()

        # ===== HISTORIAL DE CITAS =====
        st.markdown("---")
        st.markdown("### 📅 Historial de citas")

        appointments = storage.load_appointments()
        cid = selected_client.get("id", "")

        client_appts = [
            a for a in appointments
            if a.get("client_id", "") == cid
        ]

        if not client_appts:
            st.info("Este cliente no tiene citas registradas.")
        else:
            client_appts.sort(key=lambda x: x.get("start", ""))

            for a in client_appts:
                start = a.get("start", "")[:16].replace("T", " ")
                end = a.get("end", "")[:16].replace("T", " ")
                st.markdown(
                    f"""
                    <div class="appt-item">
                        <div class="t">{a.get("title", "Cita")}</div>
                        <div class="m">{start} → {end}</div>
                        <div class="m">Estado: {a.get("status", "")}</div>
                        <div class="m">{a.get("notes", "")}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown("</div>", unsafe_allow_html=True)

def page_agenda():
    ui_topbar("Agenda")
    st.markdown('<div class="panel"><div class="section-title">📅 Agenda</div>', unsafe_allow_html=True)
    st.write("Aquí irá la agenda general.")
    st.markdown("</div>", unsafe_allow_html=True)

def page_reports():
    ui_topbar("Reports")
    st.markdown('<div class="panel"><div class="section-title">📊 Reports</div>', unsafe_allow_html=True)
    st.write("Aquí irán los informes.")
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 7) MAIN
# =========================================================
inject_css()
menu = ui_sidebar()

if menu == "Dashboard":
    page_dashboard()
elif menu == "Clients":
    page_clients()
elif menu == "Agenda":
    page_agenda()
else:
    page_reports()