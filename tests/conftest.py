import pytest
import requests
import uuid
 
BASE_URL = "https://compassuol.serverest.dev"
 
 
def email_unico():
    """Gera um email único usando UUID para evitar conflitos entre testes."""
    return f"qa_{uuid.uuid4().hex[:10]}@teste.com"
 
 
def criar_usuario_admin():
    """Cria um usuário administrador e retorna id + token de login."""
    dados = {
        "nome": "Admin QA Temp",
        "email": email_unico(),
        "password": "teste1234",
        "administrador": "true",
    }
    r = requests.post(f"{BASE_URL}/usuarios", json=dados)
    assert r.status_code == 201, f"Falha ao criar admin: {r.text}"
    usuario_id = r.json()["_id"]
 
    login = requests.post(f"{BASE_URL}/login", json={
        "email": dados["email"],
        "password": dados["password"],
    })
    assert login.status_code == 200, f"Falha no login admin: {login.text}"
    token = login.json()["authorization"]
 
    return {"id": usuario_id, "email": dados["email"], "token": token}
 
 
@pytest.fixture
def usuario_cadastrado():
    """Cria um usuário comum antes do teste e remove após."""
    dados = {
        "nome": "Usuario Fixture QA",
        "email": email_unico(),
        "password": "teste123",
        "administrador": "false",
    }
    r = requests.post(f"{BASE_URL}/usuarios", json=dados)
    assert r.status_code == 201
    uid = r.json()["_id"]
 
    yield {"id": uid, **dados}
 
    requests.delete(f"{BASE_URL}/usuarios/{uid}")
 
 
@pytest.fixture
def admin_autenticado():
    """Cria um usuário admin, faz login e retorna o token. Remove o usuário após o teste."""
    dados = criar_usuario_admin()
    yield dados
    requests.delete(f"{BASE_URL}/usuarios/{dados['id']}")
 
 
@pytest.fixture
def produto_cadastrado(admin_autenticado):
    """Cria um produto antes do teste e remove após. Requer admin autenticado."""
    token = admin_autenticado["token"]
    headers = {"Authorization": token}
    dados = {
        "nome": f"Produto QA {uuid.uuid4().hex[:6]}",
        "preco": 99,
        "descricao": "Produto criado em teste automatizado",
        "quantidade": 10,
    }
    r = requests.post(f"{BASE_URL}/produtos", json=dados, headers=headers)
    assert r.status_code == 201, f"Falha ao criar produto: {r.text}"
    pid = r.json()["_id"]
 
    yield {"id": pid, **dados, "token": token}
 
    requests.delete(f"{BASE_URL}/produtos/{pid}", headers=headers)