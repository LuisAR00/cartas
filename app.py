import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(
    page_title="Para Paulina 🌻",
    page_icon="🌻",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Ocultar toda la UI de Streamlit para que solo se vea la carta
st.markdown("""
<style>
#MainMenu, header, footer { visibility: hidden; height: 0; }
.block-container { padding: 0 !important; max-width: 100% !important; }
section[data-testid="stSidebar"] { display: none; }
</style>
""", unsafe_allow_html=True)

html_path = os.path.join(os.path.dirname(__file__), "para_paulina.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Ajustar el min-height para que funcione bien dentro del iframe
html = html.replace("min-height:100dvh", "min-height:100%")

components.html(html, height=1020, scrolling=False)
