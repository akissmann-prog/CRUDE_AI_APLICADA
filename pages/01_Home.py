import streamlit as st

st.set_page_config(page_title="Aruba - Home", page_icon="🏠", layout="wide")

def auth_guard():
    if "auth" not in st.session_state or not st.session_state.auth.get("is_authenticated"):
        st.warning("Faça login para acessar.")
        st.switch_page("aruba_crude.py")

auth_guard()

user = st.session_state.auth.get("user", "Usuário")

st.title("🏠 Aruba — Home")
st.write(f"Bem-vindo, **{user}**!")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Produtos Cadastrados", len(st.session_state.products))
with col2:
    ativos = sum(1 for p in st.session_state.products.values() if p.get("ativo"))
    st.metric("Ativos", ativos)
with col3:
    inativos = len(st.session_state.products) - ativos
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
    st.session_state.auth = {"is_authenticated": False, "user": None}
    st.success("Sessão encerrada.")
    st.switch_page("aruba_crude.py")