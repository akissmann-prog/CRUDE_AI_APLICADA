import streamlit as st
import pandas as pd
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils import exclui_produto, verifica_autenticacao, filtra_produtos

st.set_page_config(page_title="Aruba - Produtos", page_icon="📋", layout="wide")

verifica_autenticacao()

st.title("📋 Produtos")

# Ações superiores
a1, a2, a3 = st.columns([1, 1, 6])
with a1:
    if st.button("⬅️ Voltar", width="stretch"):
        st.switch_page("pages/01_Home.py")
with a2:
    if st.button("➕ Novo Produto", width="stretch"):
        st.switch_page("pages/03_Cadastrar_Produto.py")

st.markdown("---")

# Filtros
f1, f2 = st.columns([2, 1])
with f1:
    termo = st.text_input("Buscar por nome", placeholder="Ex.: mouse, teclado...")
with f2:
    filtro_status = st.selectbox("Status", ["Todos", "Ativos", "Inativos"])

produtos = st.session_state.produtos  # {id: {"nome": ..., "preco": ..., ...}}

# Aplicando filtros direto no dicionário
filtrado = filtra_produtos(produtos, termo, filtro_status)

# Tabela: converte dict → DataFrame apenas para exibição
df = pd.DataFrame([{"id": id_produto, **p} for id_produto, p in filtrado.items()])
if df.empty:
    df = pd.DataFrame(columns=["id", "nome", "preco", "ativo", "imagem_url"])

st.dataframe(df, width="stretch", hide_index=True)

st.markdown("### Ações por Produto")

# Estado do "modal" de confirmação
if "confirmar_exclusao_id" not in st.session_state:
    st.session_state.confirmar_exclusao_id = None

# Exibir itens com ícones — iterando direto no dicionário filtrado
for id_produto, produto in filtrado.items():
    cols = st.columns([1, 1, 5, 1, 1])

    cols[0].write(f"**#{id_produto}**")

    if produto.get("imagem_url"):
        try:
            cols[1].image(produto["imagem_url"], width=64)
        except:
            cols[1].write("—")
    else:
        cols[1].write("—")

    cols[2].write(produto["nome"])

    if cols[3].button("🖊️", key=f"editar_{id_produto}"):
        st.session_state["id_edicao"] = id_produto
        st.switch_page("pages/04_Editar_Produto.py")

    if cols[4].button("❌", key=f"del_icon_{id_produto}"):
        st.session_state.confirmar_exclusao_id = id_produto


# "Modal" de confirmação
if st.session_state.confirmar_exclusao_id is not None:
    id_produto = st.session_state.confirmar_exclusao_id
    st.warning(f"Tem certeza que deseja excluir o produto **#{id_produto}**?")

    c1, c2 = st.columns([1, 1])
    confirmar = c1.button("Sim, excluir", key="confirm_excluir")
    cancelar = c2.button("Cancelar", key="cancelar_excluir")

    if confirmar:
        st.session_state.produtos = exclui_produto(st.session_state.produtos, id_produto)
        st.session_state.confirmar_exclusao_id = None
        st.success(f"Produto #{id_produto} excluído com sucesso!")
        st.rerun()

    if cancelar:
        st.session_state.confirmar_exclusao_id = None
        st.info("Exclusão cancelada.")
        st.rerun()
