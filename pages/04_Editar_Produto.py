import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils import salva_produtos

st.set_page_config(page_title="Aruba - Editar Produto", page_icon="✏️", layout="centered")

def auth_guard():
    if "auth" not in st.session_state or not st.session_state.auth.get("is_authenticated"):
        st.warning("Faça login para acessar.")
        st.switch_page("aruba_crude.py")

auth_guard()

pid = st.session_state.get("edit_id")
if pid is None:
    st.warning("Nenhum produto selecionado para editar.")
    st.switch_page("pages/02_Produtos.py")

# Busca produto no dicionário — acesso direto por chave
produto = st.session_state.products.get(pid)
if produto is None:
    st.error("Produto não encontrado.")
    st.switch_page("pages/02_Produtos.py")

st.title(f"✏️ Editar Produto #{pid}")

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
    if not nome:
        st.error("Informe o nome do produto.")
    else:
        # Monta o produto atualizado separadamente
        produto_atualizado = {
            "nome": nome,
            "preco": float(preco),
            "ativo": bool(ativo),
            "imagem_url": imagem_url or None
        }

        # Atualiza o dicionário em memória e persiste
        produtos = st.session_state.products
        produtos[pid] = produto_atualizado
        st.session_state.products = produtos
        salva_produtos(st.session_state.products)
        st.success("Produto atualizado com sucesso!")
        st.switch_page("pages/02_Produtos.py")

if excluir:
    novo_produtos = {}
    for chave, produto in st.session_state.products.items():
        if chave != pid:
            novo_produtos[chave] = produto
    st.session_state.products = novo_produtos
    salva_produtos(st.session_state.products)
    st.success("Produto excluído.")
    st.switch_page("pages/02_Produtos.py")