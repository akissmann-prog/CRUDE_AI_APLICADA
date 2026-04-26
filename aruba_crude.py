import streamlit as st
from utils import carrega_produtos, autentica_usuario

st.set_page_config(page_title="Aruba - Login", page_icon="🟦", layout="centered")

# --------------------
def inicializa_estado():
    if "auth" not in st.session_state:
        st.session_state.auth = {"autenticado": False, "user": None}
    if "produtos" not in st.session_state:
        st.session_state.produtos = carrega_produtos()
    if "proximo_id" not in st.session_state:
        ids = list(st.session_state.produtos.keys())
        st.session_state.proximo_id = (max(ids) + 1) if ids else 1

def fazer_login(username, password):
    if autentica_usuario(username.strip(), password):
        st.session_state.auth = {"autenticado": True, "user": username.strip()}
        st.success("Login efetuado! Use o menu lateral para navegar.")
        st.switch_page("pages/01_Home.py")
    else:
        st.error("Credenciais inválidas.")

# ---------- UI ----------
inicializa_estado()

st.title("🟦 Aruba")
st.caption("App de exemplo para CRUD de produtos.")
st.markdown("---")

st.subheader("Login")
with st.form("login_form", clear_on_submit=False):
    col1, col2 = st.columns(2)
    with col1:
        username = st.text_input("Usuário", value="andre")
    with col2:
        password = st.text_input("Senha", type="password", value="")
    submit = st.form_submit_button("Entrar", width="stretch")

if submit:
    fazer_login(username, password)

st.info("Usuários disponíveis: **andre** / admin123  |  **admin** / admin123")
st.markdown(
    """
    **Páginas disponíveis após login**:
    - Home (boas-vindas)
    - Produtos (lista e navegação para edição)
    - Cadastrar Produto
    - Editar Produto
    """
)
