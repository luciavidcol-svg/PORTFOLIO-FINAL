import streamlit as st

st.set_page_config(
    page_title="Portfolio — Lucía Vidal",
    page_icon="✨",
    layout="wide",
)

# --- CONEXIÓN OPCIONAL A SUPABASE ---
supabase = None
try:
    if "SUPABASE_URL" in st.secrets and "SUPABASE_KEY" in st.secrets:
        from supabase import create_client
        supabase = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])
except Exception:
    supabase = None

# --- ESTILOS SENCILLOS ---
st.markdown(
    """
    <style>
        .block-container { padding-top: 2rem; max-width: 1100px; }
        .tarjeta {
            border: 1px solid rgba(128, 128, 128, 0.25);
            border-radius: 14px;
            padding: 18px;
            margin-bottom: 18px;
        }
        .etiqueta {
            display: inline-block;
            font-size: 0.8rem;
            padding: 3px 10px;
            border-radius: 999px;
            background: rgba(128, 128, 128, 0.15);
            margin-bottom: 8px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- MENÚ LATERAL ---
with st.sidebar:
    st.title("Lucía Vidal")
    st.caption("Portfolio personal")
    seccion = st.radio(
        "Ir a:",
        ["🏠 Inicio", "💼 Proyectos", "🛠️ Taller y proceso", "✉️ Contacto"],
    )
    st.divider()
    if supabase:
        st.success("Supabase conectado")
    else:
        st.info("Modo local / listo para Supabase")

# --- SECCIÓN 1: INICIO ---
if seccion == "🏠 Inicio":
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown('<span class="etiqueta">PORTFOLIO</span>', unsafe_allow_html=True)
        st.title("Hola, soy Lucía Vidal")
        st.write(
            "Aquí presento mis proyectos, procesos de trabajo y piezas creativas. "
            "Esta web está montada con Streamlit, GitHub y Supabase para ir actualizándola fácilmente."
        )
        st.write("**Áreas de trabajo:** Diseño · Creatividad · Desarrollo de proyectos")
    with col2:
        try:
            st.image("assets/retrat.jpg", caption="Lucía Vidal", use_container_width=True)
        except Exception:
            st.info("Sube tu foto a `assets/retrat.jpg` cuando quieras mostrarla aquí.")

# --- SECCIÓN 2: PROYECTOS ---
elif seccion == "💼 Proyectos":
    st.title("Proyectos")
    st.write("Selección de trabajos principales.")

    proyectos = [
        {"titulo": "Proyecto 01", "desc": "Descripción breve del primer proyecto.", "img": "assets/p1.png"},
        {"titulo": "Proyecto 02", "desc": "Descripción breve del segundo proyecto.", "img": "assets/p2.png"},
        {"titulo": "Proyecto 03", "desc": "Descripción breve del tercer proyecto.", "img": "assets/p3.png"},
        {"titulo": "Proyecto 04", "desc": "Descripción breve del cuarto proyecto.", "img": "assets/p4.webp"},
    ]

    for i in range(0, len(proyectos), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(proyectos):
                p = proyectos[i + j]
                with col:
                    st.markdown('<div class="tarjeta">', unsafe_allow_html=True)
                    try:
                        st.image(p["img"], use_container_width=True)
                    except Exception:
                        st.caption(f"Imagen pendiente: `{p['img']}`")
                    st.subheader(p["titulo"])
                    st.write(p["desc"])
                    st.markdown("</div>", unsafe_allow_html=True)

# --- SECCIÓN 3: TALLER Y PROCESO ---
elif seccion == "🛠️ Taller y proceso":
    st.title("Taller y proceso")
    st.write("Pruebas, bocetos y evolución del trabajo.")

    fotos_taller = [
        "assets/taller1.jpg",
        "assets/taller2.jpg",
        "assets/taller3.jpg",
        "assets/taller4.jpg",
    ]
    cols = st.columns(2)
    for idx, ruta in enumerate(fotos_taller):
        with cols[idx % 2]:
            try:
                st.image(ruta, caption=f"Proceso {idx + 1}", use_container_width=True)
            except Exception:
                st.info(f"Añade `{ruta}` para ver esta imagen.")

# --- SECCIÓN 4: CONTACTO ---
elif seccion == "✉️ Contacto":
    st.title("Contacto")
    st.write("¿Hablamos sobre un proyecto o colaboración?")

    with st.form("form_contacto"):
        nombre = st.text_input("Tu nombre")
        correo = st.text_input("Tu correo")
        mensaje = st.text_area("Mensaje")
        enviado = st.form_submit_button("Enviar mensaje")

        if enviado:
            if nombre and correo and mensaje:
                if supabase:
                    try:
                        supabase.table("mensajes").insert({
                            "nombre": nombre,
                            "correo": correo,
                            "mensaje": mensaje,
                        }).execute()
                        st.success("Mensaje guardado correctamente en Supabase.")
                    except Exception as e:
                        st.error(f"No se pudo guardar en Supabase: {e}")
                else:
                    st.success("Mensaje preparado (conecta Supabase para guardarlo automáticamente).")
            else:
                st.warning("Completa nombre, correo y mensaje antes de enviar.")
