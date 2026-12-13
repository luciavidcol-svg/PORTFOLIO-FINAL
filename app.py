from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Lucía Vidal Colmenero — Portfolio",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta márgenes y barras de Streamlit para que se vea a pantalla completa como la web original
st.markdown(
    """
    <style>
        #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
            display: none !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            border: 0 !important;
            width: 100vw !important;
            min-height: 100vh !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "index.html"
if html_path.exists():
    html_content = html_path.read_text(encoding="utf-8")
    components.html(html_content, height=4800, scrolling=True)
else:
    st.error("Falta subir `index.html` a la raíz del repositorio.")
