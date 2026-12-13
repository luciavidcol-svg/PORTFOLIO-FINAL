import base64
import mimetypes
import re
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Lucía Vidal Colmenero — Portfolio",
    layout="wide",
    initial_sidebar_state="collapsed",
)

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


def embed_local_images(html: str, base_dir: Path) -> str:
    def replacer(match: re.Match) -> str:
        rel_path = match.group(1).strip()
        if rel_path.startswith(("http://", "https://", "data:")):
            return match.group(0)

        img_file = (base_dir / rel_path).resolve()
        if not img_file.exists() or not img_file.is_file():
            return match.group(0)

        mime_type, _ = mimetypes.guess_type(str(img_file))
        if not mime_type:
            ext = img_file.suffix.lower()
            mime_map = {
                ".jpg": "image/jpeg",
                ".jpeg": "image/jpeg",
                ".png": "image/png",
                ".webp": "image/webp",
                ".gif": "image/gif",
            }
            mime_type = mime_map.get(ext, "image/jpeg")

        b64_data = base64.b64encode(img_file.read_bytes()).decode("ascii")
        return f'src="data:{mime_type};base64,{b64_data}"'

    return re.sub(r'src="([^"]+)"', replacer, html)


base_dir = Path(__file__).parent
html_path = base_dir / "index.html"

if html_path.exists():
    raw_html = html_path.read_text(encoding="utf-8")
    html_with_imgs = embed_local_images(raw_html, base_dir)
    components.html(html_with_imgs, height=5200, scrolling=True)
else:
    st.error("Falta subir `index.html` a la raíz del repositorio.")
