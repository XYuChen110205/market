import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(
    page_title="LawLink - AI Legal Platform",
    page_icon="⚖️",
    layout="wide"
)

# 隐藏Streamlit默认元素
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.block-container {padding: 0 !important;}
</style>
""", unsafe_allow_html=True)

# 读取HTML文件
html_path = os.path.join(os.path.dirname(__file__), "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# 渲染HTML
components.html(html_content, height=6000, scrolling=True)
