import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils import salva_produtos

st.set_page_config(page_title="Aruba - Cadastrar Produto", page_icon="➕", layout="centered")

def auth_guard():
    if "auth" not in st.session_state or not st.session_state.auth.get("is_authenticated"):
        st.warning("Faça login para acessar.")
        st.switch_page("aruba_crude.py")

auth_guard()

st.title("➕ Cadastrar Produto")

c_top = st.columns([1,1,2])
with c_top[0]:
    if st.button("⬅️ Voltar", width="stretch"):
        st.switch_page("pages/02_Produtos.py")
with c_top[1]:
    if st.button("🏠 Home", width="stretch"):
        st.switch_page("pages/01_Home.py")

st.markdown("---")

with st.form("form_cadastro", clear_on_submit=True):
    nome = st.text_input("Nome do produto", placeholder="Ex.: Teclado RGB")
    preco = st.number_input("Preço (R$)", min_value=0.0, step=0.5, format="%.2f")
    imagem_url = st.text_input("URL da imagem do produto", placeholder="https://...")
    ativo = st.checkbox("Ativo", value=True)

    col = st.columns([1,1,1])
    salvar = col[0].form_submit_button("Salvar", width="stretch")
    limpar = col[1].form_submit_button("Limpar", width="stretch")

if salvar:
    if not nome:
        st.error("Informe o nome do produto.")
    else:
        # Monta o novo produto separadamente
        novo_id = st.session_state.next_id
        novo_produto = {
            "nome": nome,
            "preco": float(preco),
            "ativo": bool(ativo),
            "imagem_url": imagem_url or None
        }

        # Atualiza o dicionário em memória e persiste
        produtos = st.session_state.products
        produtos[novo_id] = novo_produto
        st.session_state.products = produtos
        st.session_state.next_id += 1
        salva_produtos(st.session_state.products)
        st.success(f"Produto **{nome}** cadastrado!")
        st.switch_page("pages/02_Produtos.py")


        