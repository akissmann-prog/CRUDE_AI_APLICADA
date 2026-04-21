import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
USERS_FILE = os.path.join(DATA_DIR, "users.json")


def carrega_produtos():
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    produtos = {}
    for chave, produto in data.items():
        # JSON só suporta chaves string; convertemos para int ao carregar
        produtos[int(chave)] = produto
    return produtos


def salva_produtos(products):
    data = {}
    for chave, produto in products.items():
        # Convertemos chaves int → string para salvar em JSON
        data[str(chave)] = produto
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
