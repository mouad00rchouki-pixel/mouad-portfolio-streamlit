"""Serve the complete portfolio as a self-contained Streamlit component."""
from pathlib import Path
from zipfile import ZipFile
import tempfile
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Mouad Rchouki — Portfolio", page_icon="🎨", layout="wide", initial_sidebar_state="collapsed")
st.html("""
<style>
header[data-testid="stHeader"] {display:none;}
[data-testid="stMainBlockContainer"] {padding:0;max-width:none;}
[data-testid="stVerticalBlock"] {gap:0;}
iframe[title="streamlit_app.mouad_portfolio"] {width:100%;height:100dvh!important;border:0;display:block;}
[data-testid="stAppViewContainer"] {background:#15191e;}
</style>
""")
@st.cache_resource
def portfolio_directory():
    # The bundled site includes all HTML pages, images, scripts, and PDFs.
    directory = Path(tempfile.mkdtemp(prefix="mouad-portfolio-"))
    with ZipFile(Path(__file__).parent / "frontend.zip") as bundle:
        bundle.extractall(directory)
    return str(directory)

portfolio = components.declare_component("mouad_portfolio", path=portfolio_directory())
portfolio(key="portfolio")
