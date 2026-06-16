
import requests
import uuid
from tests.conftest import BASE_URL, email_unico
 
ENDPOINT = f"{BASE_URL}/login"
 
 
def criar_usuario_temp():
    # Cria um usuário temporário para os testes de login e retorna seus dados.
    dados = {
        "nome": "Usuario Login QA",
        "email": email_unico(),
        "password": "senha_login_123",
        "administrador": "false",
    }
    r = requests.post(f"{BASE_URL}/usuarios", json=dados)
    assert r.status_code == 201
    return {"id": r.json()["_id"], **dados}
 
 
class TestLogin:
 
    def test_login_credenciais_corretas_retorna_200(self):
        # Faz login com email e senha válidos de um usuário existente.Espera HTTP 200 e um token de autorização no corpo da resposta.
        usuario = criar_usuario_temp()
 
        try:
            response = requests.post(ENDPOINT, json={
                "email": usuario["email"],
                "password": usuario["password"],
            })
 
            assert response.status_code == 200
            body = response.json()
            assert "authorization" in body, "Token de autorização ausente na resposta"
            assert body["authorization"].startswith("Bearer "), "Token não começa com 'Bearer '"
        finally:
            requests.delete(f"{BASE_URL}/usuarios/{usuario['id']}")
 
    def test_login_senha_errada_retorna_401(self):
        # Tenta fazer login com o email correto mas a senha errada. A API deve retornar HTTP 401 e mensagem de erro de credenciais.

        usuario = criar_usuario_temp()
 
        try:
            response = requests.post(ENDPOINT, json={
                "email": usuario["email"],
                "password": "senha_completamente_errada",
            })
 
            assert response.status_code == 401
            body = response.json()
            assert "message" in body
        finally:
            requests.delete(f"{BASE_URL}/usuarios/{usuario['id']}")
 
    def test_login_email_inexistente_retorna_401(self):
        # Tenta fazer login com um email que não existe na base de dados. A API deve retornar HTTP 401.
        response = requests.post(ENDPOINT, json={
            "email": f"naoexiste_{uuid.uuid4().hex}@fake.com",
            "password": "qualquersenha",
        })
 
        assert response.status_code == 401
        body = response.json()
        assert "message" in body
 
    def test_login_sem_email_retorna_400(self):
        # Envia o payload de login sem o campo 'email'. A API deve retornar HTTP 400 indicando o campo ausente.
        response = requests.post(ENDPOINT, json={"password": "teste123"})
 
        assert response.status_code == 400
        body = response.json()
        assert "email" in body
 
    def test_login_sem_password_retorna_400(self):
        # Envia o payload de login sem o campo 'password'. A API deve retornar HTTP 400 indicando o campo ausente.
        response = requests.post(ENDPOINT, json={"email": "alguem@teste.com"})
 
        assert response.status_code == 400
        body = response.json()
        assert "password" in body