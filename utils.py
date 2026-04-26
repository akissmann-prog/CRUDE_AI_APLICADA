import json
import os
import streamlit as st

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
USERS_FILE = os.path.join(DATA_DIR, "users.json")


def carrega_produtos():
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    produtos = {}
    for id_produto, produto in data.items():
        # JSON só suporta chaves string; convertemos para int ao carregar
        produtos[int(id_produto)] = produto
    return produtos


def salva_produtos(products):
    data = {}
    for id_produto, produto in products.items():
        # Convertemos chaves int → string para salvar em JSON
        data[str(id_produto)] = produto
        
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def carrega_usuarios():
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def autentica_usuario(username, password):
    users = carrega_usuarios()
    for user in users:
        if user["username"] == username and user["password"] == password:
            return True
    return False


def valida_nome(nome):
    if not nome or not nome.strip():
        raise ValueError("O nome do produto não pode ser vazio.")


def edita_produto(produtos, id_produto, nome, preco, ativo, imagem_url):
    valida_nome(nome)
    produtos[id_produto] = {
        "nome": nome,
        "preco": float(preco),
        "ativo": bool(ativo),
        "imagem_url": imagem_url or None,
    }
    salva_produtos(produtos)
    return produtos


def cadastra_produto(produtos, proximo_id, nome, preco, ativo, imagem_url):
    valida_nome(nome)
    produtos[proximo_id] = {
        "nome": nome,
        "preco": float(preco),
        "ativo": bool(ativo),
        "imagem_url": imagem_url or None,
    }
    salva_produtos(produtos)
    return produtos


def exclui_produto(produtos, id_produto):
    novo_produtos = {}

    for id_atual, produto in produtos.items():
        if id_atual != id_produto:
            novo_produtos[id_atual] = produto

    salva_produtos(novo_produtos)
    return novo_produtos


def verifica_autenticacao():
    if "auth" not in st.session_state or not st.session_state.auth.get("autenticado"):
        st.warning("Faça login para acessar.")
        st.switch_page("aruba_crude.py")


def filtra_produtos(produtos, termo, filtro_status):
    return {
        id_produto: produto for id_produto, produto in produtos.items()
        if (not termo or termo.lower() in produto["nome"].lower())
        and (
            filtro_status == "Todos"
            or (filtro_status == "Ativos" and produto["ativo"])
            or (filtro_status == "Inativos" and not produto["ativo"])
        )
    }
