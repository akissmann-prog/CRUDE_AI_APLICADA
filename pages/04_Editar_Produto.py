import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils import edita_produto, exclui_produto, verifica_autenticacao

st.set_page_config(page_title="Aruba - Editar Produto", page_icon="✏️", layout="centered")

verifica_autenticacao()

id_produto = st.session_state.get("id_edicao")
if id_produto is None:
    st.warning("Nenhum produto selecionado para editar.")
    st.switch_page("pages/02_Produtos.py")

# Busca produto no dicionário — acesso direto por chave
produto = st.session_state.produtos.get(id_produto)
if produto is None:
    st.error("Produto não encontrado.")
    st.switch_page("pages/02_Produtos.py")

st.title(f"✏️ Editar Produto #{id_produto}")

c_top = st.columns([1,1,2])
with c_top[0]:
    if st.button("⬅️ Voltar", width="stretch"):
        st.switch_page("pages/02_Produtos.py")
with c_top[1]:
    if st.button("🏠 Home", width="stretch"):
        st.switch_page("pages/01_Home.py")

st.markdown("---")

with st.form("form_editar", clear_on_submit=False):
    nome = st.text_input("Nome do produto", value=produto["nome"])
    preco = st.number_input("Preço (R$)", min_value=0.0, step=0.5, format="%.2f", value=float(produto["preco"]))
    ativo = st.checkbox("Ativo", value=bool(produto["ativo"]))
    imagem_url = st.text_input(
        "URL da imagem do produto",
        value=produto.get("imagem_url") or ""
    )

    col = st.columns([1,1,1])
    salvar = col[0].form_submit_button("Salvar alterações", width="stretch")
    excluir = col[1].form_submit_button("Excluir", width="stretch")

if produto.get("imagem_url"):
    try:
        st.image(produto["imagem_url"], width=128)
    except:
        pass

if salvar:
    try:
        st.session_state.produtos = edita_produto(
            st.session_state.produtos, id_produto, nome, preco, ativo, imagem_url
        )
        st.success("Produto atualizado com sucesso!")
        st.switch_page("pages/02_Produtos.py")
    except ValueError as e:
        st.error(str(e))

if excluir:
    st.session_state.produtos = exclui_produto(st.session_state.produtos, id_produto)
    st.success("Produto excluído.")
    st.switch_page("pages/02_Produtos.py")
