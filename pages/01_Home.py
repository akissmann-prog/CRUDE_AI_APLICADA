import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils import verifica_autenticacao

st.set_page_config(page_title="Aruba - Home", page_icon="🏠", layout="wide")

verifica_autenticacao()

user = st.session_state.auth.get("user", "Usuário")

st.title("🏠 Aruba — Home")
st.write(f"Bem-vindo, **{user}**!")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Produtos Cadastrados", len(st.session_state.produtos))
with col2:
    ativos = sum(1 for produto in st.session_state.produtos.values() if produto.get("ativo"))
    st.metric("Ativos", ativos)
with col3:
    inativos = len(st.session_state.produtos) - ativos
    st.metric("Inativos", inativos)

st.markdown("---")
st.subheader("Ações rápidas")
c1, c2 = st.columns(2)
with c1:
    if st.button("📦 Ver Produtos", width="stretch"):
        st.switch_page("pages/02_Produtos.py")
with c2:
    if st.button("➕ Cadastrar Produto", width="stretch"):
        st.switch_page("pages/03_Cadastrar_Produto.py")

st.markdown("---")
if st.button("Sair", type="secondary"):
    st.session_state.auth = {"autenticado": False, "user": None}
    st.success("Sessão encerrada.")
    st.switch_page("aruba_crude.py")
