import requests
import uuid
from tests.conftest import BASE_URL
 
ENDPOINT = f"{BASE_URL}/produtos"
 
 
class TestListarProdutos:
 
    def test_listar_produtos_retorna_status_200(self):
        # Verifica que GET /produtos responde com HTTP 200. Confirma que o endpoint está acessível.
        response = requests.get(ENDPOINT)
        assert response.status_code == 200
 
    def test_listar_produtos_retorna_estrutura_correta(self):
        # Valida que o corpo da resposta contém 'quantidade' (int) e 'produtos' (lista), conforme o contrato da API.
        response = requests.get(ENDPOINT)
        body = response.json()
 
        assert "quantidade" in body
        assert "produtos" in body
        assert isinstance(body["quantidade"], int)
        assert isinstance(body["produtos"], list)
 
    def test_listar_produtos_json_schema(self):
        # [Extra 1 — JSON Schema] Valida a estrutura de cada item retornado na lista de produtos: campos obrigatórios e tipos.
        response = requests.get(ENDPOINT)
        body = response.json()
 
        campos_obrigatorios = {"nome", "preco", "descricao", "quantidade", "_id"}
 
        for produto in body["produtos"][:5]:  # valida até 5 itens
            campos_presentes = set(produto.keys())
            ausentes = campos_obrigatorios - campos_presentes
            assert not ausentes, f"Campos ausentes no produto: {ausentes}"
            assert isinstance(produto["preco"], (int, float))
            assert isinstance(produto["quantidade"], int)
            assert isinstance(produto["nome"], str)
 
 
class TestCadastrarProduto:
 
    def test_cadastrar_produto_com_token_admin_retorna_201(self, admin_autenticado):
        # Cadastra um produto enviando o token de administrador no header. Confirma HTTP 201 e presença do '_id' na resposta.
        headers = {"Authorization": admin_autenticado["token"]}
        dados = {
            "nome": f"Produto Teste {uuid.uuid4().hex[:6]}",
            "preco": 150,
            "descricao": "Produto criado em teste automatizado",
            "quantidade": 5,
        }
        response = requests.post(ENDPOINT, json=dados, headers=headers)
 
        assert response.status_code == 201
        body = response.json()
        assert "_id" in body
        assert body["message"] == "Cadastro realizado com sucesso"
 
        # Limpeza
        requests.delete(f"{ENDPOINT}/{body['_id']}", headers=headers)
 
    def test_cadastrar_produto_sem_token_retorna_401(self):
        # Tenta cadastrar um produto sem enviar o token de autorização. A API deve retornar HTTP 401 informando que não está autorizado.
        dados = {
            "nome": "Produto Sem Token",
            "preco": 50,
            "descricao": "Não deve ser criado",
            "quantidade": 1,
        }
        response = requests.post(ENDPOINT, json=dados)
 
        assert response.status_code == 401
        body = response.json()
        assert "message" in body
 
    def test_cadastrar_produto_nome_duplicado_retorna_400(self, produto_cadastrado):
        # Tenta cadastrar um produto com o mesmo nome de um já existente. A API deve retornar HTTP 400 indicando duplicidade.
        headers = {"Authorization": produto_cadastrado["token"]}
        dados_duplicados = {
            "nome": produto_cadastrado["nome"],  # mesmo nome
            "preco": 200,
            "descricao": "Tentativa duplicada",
            "quantidade": 3,
        }
        response = requests.post(ENDPOINT, json=dados_duplicados, headers=headers)
 
        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert "Já existe" in body["message"]
 
 
class TestBuscarProdutoPorId:
 
    def test_buscar_produto_por_id_valido_retorna_200(self, produto_cadastrado):
        # Busca um produto pelo '_id' e verifica que os dados retornados correspondem ao produto criado pela fixture.
        pid = produto_cadastrado["id"]
        response = requests.get(f"{ENDPOINT}/{pid}")
 
        assert response.status_code == 200
        body = response.json()
        assert body["_id"] == pid
        assert body["nome"] == produto_cadastrado["nome"]
        assert body["preco"] == produto_cadastrado["preco"]
 
    def test_buscar_produto_json_schema(self, produto_cadastrado):
        # [Extra 1 — JSON Schema] Valida que a resposta de GET /produtos/{id} contém todos os campos esperados com os tipos corretos.
        pid = produto_cadastrado["id"]
        response = requests.get(f"{ENDPOINT}/{pid}")
        body = response.json()
 
        assert isinstance(body.get("nome"), str)
        assert isinstance(body.get("preco"), (int, float))
        assert isinstance(body.get("descricao"), str)
        assert isinstance(body.get("quantidade"), int)
        assert isinstance(body.get("_id"), str)
 
    def test_buscar_produto_id_inexistente_retorna_400(self):
        # Busca por um ID que não existe na base. A API deve retornar HTTP 400 com mensagem de 'não encontrado'.
        response = requests.get(f"{ENDPOINT}/0000000000000000")
 
        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert "não encontrado" in body["message"]
 
 
class TestAtualizarProduto:
 
    def test_atualizar_produto_existente_retorna_200(self, produto_cadastrado):
        # Atualiza os dados de um produto existente via PUT com token de admin. Confirma HTTP 200 e mensagem de sucesso.
        pid = produto_cadastrado["id"]
        headers = {"Authorization": produto_cadastrado["token"]}
        dados_atualizados = {
            "nome": f"Produto Atualizado {uuid.uuid4().hex[:6]}",
            "preco": 299,
            "descricao": "Descrição atualizada em teste",
            "quantidade": 20,
        }
        response = requests.put(f"{ENDPOINT}/{pid}", json=dados_atualizados, headers=headers)
 
        assert response.status_code == 200
        body = response.json()
        assert body["message"] == "Registro alterado com sucesso"
 
    def test_atualizar_produto_sem_token_retorna_401(self, produto_cadastrado):
        # Tenta atualizar um produto sem enviar o token de autorização. A API deve retornar HTTP 401.
        pid = produto_cadastrado["id"]
        dados = {
            "nome": "Nome sem auth",
            "preco": 10,
            "descricao": "Não deve atualizar",
            "quantidade": 1,
        }
        response = requests.put(f"{ENDPOINT}/{pid}", json=dados)
 
        assert response.status_code == 401
 
 
class TestExcluirProduto:
 
    def test_excluir_produto_existente_retorna_200(self, admin_autenticado):
        # Cria um produto e em seguida o exclui via DELETE com token de admin. Confirma HTTP 200 e mensagem de sucesso. Não usa a fixture produto_cadastrado para evitar conflito no teardown.
        headers = {"Authorization": admin_autenticado["token"]}
        dados = {
            "nome": f"Produto Para Deletar {uuid.uuid4().hex[:6]}",
            "preco": 10,
            "descricao": "Será deletado no teste",
            "quantidade": 1,
        }
        criacao = requests.post(ENDPOINT, json=dados, headers=headers)
        assert criacao.status_code == 201
        pid = criacao.json()["_id"]
 
        response = requests.delete(f"{ENDPOINT}/{pid}", headers=headers)
 
        assert response.status_code == 200
        body = response.json()
        assert body["message"] == "Registro excluído com sucesso"
 
    def test_excluir_produto_id_inexistente_retorna_200(self, admin_autenticado):
        # Tenta excluir um produto com ID que não existe. A API retorna HTTP 200 informando que nenhum registro foi excluído (comportamento idempotente).
        headers = {"Authorization": admin_autenticado["token"]}
        response = requests.delete(f"{ENDPOINT}/0000000000000000", headers=headers)
 
        assert response.status_code == 200
        body = response.json()
        assert "Nenhum registro excluído" in body["message"]
 