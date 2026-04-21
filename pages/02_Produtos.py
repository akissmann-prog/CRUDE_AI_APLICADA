import streamlit as st
import pandas as pd
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils import salva_produtos

st.set_page_config(page_title="Aruba - Produtos", page_icon="📋", layout="wide")

def auth_guard():
    if "auth" not in st.session_state or not st.session_state.auth.get("is_authenticated"):
        st.warning("Faça login para acessar.")
        st.switch_page("aruba_crude.py")

auth_guard()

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

produtos = st.session_state.products  # {id: {"nome": ..., "preco": ..., ...}}

# Aplicando filtros direto no dicionário
filtrado = {
    pid: p for pid, p in produtos.items()
    if (not termo or termo.lower() in p["nome"].lower())
    and (
        filtro_status == "Todos"
        or (filtro_status == "Ativos" and p["ativo"])
        or (filtro_status == "Inativos" and not p["ativo"])
    )
}

# Tabela: converte dict → DataFrame apenas para exibição
df = pd.DataFrame([{"id": pid, **p} for pid, p in filtrado.items()])
if df.empty:
    df = pd.DataFrame(columns=["id", "nome", "preco", "ativo", "imagem_url"])

st.dataframe(df, width="stretch", hide_index=True)

st.markdown("### Ações por Produto")

# Estado do "modal" de confirmação
if "confirm_delete_id" not in st.session_state:
    st.session_state.confirm_delete_id = None

# Exibir itens com ícones — iterando direto no dicionário filtrado
for pid, produto in filtrado.items():
    cols = st.columns([1, 1, 5, 1, 1])

    cols[0].write(f"**#{pid}**")

    if produto.get("imagem_url"):
        try:
            cols[1].image(produto["imagem_url"], width=64)
        except:
            cols[1].write("—")
    else:
        cols[1].write("—")

    cols[2].write(produto["nome"])

    if cols[3].button("🖊️", key=f"editar_{pid}"):
        st.session_state["edit_id"] = pid
        st.switch_page("pages/04_Editar_Produto.py")

    if cols[4].button("❌", key=f"del_icon_{pid}"):
        st.session_state.confirm_delete_id = pid


# "Modal" de confirmação
if st.session_state.confirm_delete_id is not None:
    pid = st.session_state.confirm_delete_id
    st.warning(f"Tem certeza que deseja excluir o produto **#{pid}**?")

    c1, c2 = st.columns([1, 1])
    confirmar = c1.button("Sim, excluir", key="confirm_excluir")
    cancelar = c2.button("Cancelar", key="cancelar_excluir")

    if confirmar:
        novo_produtos = {}

        for chave, produto in st.session_state.products.items():
            if chave != pid:
                novo_produtos[chave] = produto

        st.session_state.products = novo_produtos
        salva_produtos(st.session_state.products)
        st.session_state.confirm_delete_id = None
        st.success(f"Produto #{pid} excluído com sucesso!")
        st.rerun()

    if cancelar:
        st.session_state.confirm_delete_id = None
        st.info("Exclusão cancelada.")
        st.rerun()