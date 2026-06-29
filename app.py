import base64
import mimetypes
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Miritika Sivasankaran | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
)

ROOT = Path(__file__).resolve().parent
PORTFOLIO_DIR = ROOT / "portfolio-site"


def data_uri(path: Path) -> str:
    mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def render_portfolio() -> None:
    html = (PORTFOLIO_DIR / "index.html").read_text(encoding="utf-8")
    css = (PORTFOLIO_DIR / "styles.css").read_text(encoding="utf-8")
    script = (PORTFOLIO_DIR / "script.js").read_text(encoding="utf-8")

    replacements = {
        '<link rel="stylesheet" href="styles.css" />': f"<style>{css}</style>",
        '<script src="script.js"></script>': f"<script>{script}</script>",
        "assets/loan-er-diagram.png": data_uri(PORTFOLIO_DIR / "assets" / "loan-er-diagram.png"),
        "assets/biterush-er-diagram.png": data_uri(PORTFOLIO_DIR / "assets" / "biterush-er-diagram.png"),
        "assets/biterush-logo.png": data_uri(PORTFOLIO_DIR / "assets" / "biterush-logo.png"),
        "Miritika-Sivasankaran-Resume.pdf": data_uri(PORTFOLIO_DIR / "Miritika-Sivasankaran-Resume.pdf"),
        "portfolio-onepage.html": data_uri(PORTFOLIO_DIR / "portfolio-onepage.html"),
    }

    for old, new in replacements.items():
        html = html.replace(old, new)

    components.html(html, height=5200, scrolling=True)


render_portfolio()
