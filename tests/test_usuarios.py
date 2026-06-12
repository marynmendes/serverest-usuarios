import requests

ENDPOINT = "https://compassuol.serverest.dev/usuarios"

class TestListarUsuarios:

    # Verifica que GET /usuarios responde com HTTP 200 OK.
    def test_listar_usuarios_retorna_status_200(self):
        response = requests.get(ENDPOINT)
        assert response.status_code == 200

    # Valida que o corpo da resposta contém os campos 'quantidade' (int) e 'usuarios' (lista)
    def test_listar_usuarios_retorna_estrutura_correta(self):
        response = requests.get(ENDPOINT)
        body = response.json()
        assert "quantidade" in body, "Campo 'quantidade' ausente na resposta"
        assert "usuarios" in body, "Campo 'usuarios' ausente na resposta"
        assert isinstance(body["quantidade"], int)
        assert isinstance(body["usuarios"], list)

class TestCadastrarUsuario:

    # Cadastra um usuário com todos os campos válidos e confirma HTTP 201 Created.
    def test_cadastrar_usuario_valido_retorna_status_201(self):
        dados = {
            "nome": "Usuario Teste QA",
            "email": "usuario1@testando.qa",
            "password": "teste123",
            "administrador": "false",
        }
        response = requests.post(ENDPOINT, json=dados)

        assert response.status_code == 201
        body = response.json()
        assert "message" in body
        assert "_id" in body

        requests.delete(ENDPOINT + f"/{body['_id']}")

    # Tenta cadastrar um segundo usuário com o mesmo email de um já existente. 
    # A API deve rejeitar com HTTP 400 e informar que o email já está em uso.
    def test_cadastrar_usuario_email_duplicado_retorna_400(self):
        dados_duplicados = {
            "nome": "Outro Nome",
            "email": "fulano@qa.com",
            "password": "outrasenha",
            "administrador": "false",
        }
        response = requests.post(ENDPOINT, json=dados_duplicados)

        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert "já está sendo usado" in body["message"]

class TestBuscarUsuarioPorId:

    # Busca um usuário pelo seu '_id', valida os dados retornados e confirma HTTP 200.
    def test_buscar_usuario_por_id_valido_retorna_status_200(self):
        usuario_id = "1MQNVzpBcCsI2jSk"
        response = requests.get(ENDPOINT + f"/{usuario_id}")

        assert response.status_code == 200
        body = response.json()
        assert body["_id"] == usuario_id
        assert body["nome"] == "Fernanda Bastos"
        assert body["email"] == "teste_6b12385c-0ef3-4b29-a0ab-017dea3f9016@qa.com.br"

    # Tenta buscar um usuário com um ID que não existe na base.
    # A API deve retornar HTTP 400 com mensagem de erro adequada
    def test_buscar_usuario_id_inexistente_retorna_400(self):
        id_falso = "0000000000000000"
        response = requests.get(ENDPOINT + f"/{id_falso}")

        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert "não encontrado" in body["message"]

class TestAtualizarUsuario:

    # Atualiza o nome e email de um usuário existente via PUT.
    # Confirma HTTP 200 e mensagem de sucesso na resposta.
    def test_atualizar_usuario_existente_retorna_200(self):
        usuario_id = "1RuRaRJZqgr59u0j"
        dados_atualizados = {
            "nome": "Nome Atualizado QA",
            "email": "usuario3@testando.qa",
            "password": "novasenha123",
            "administrador": "false",
        }
        response = requests.put(ENDPOINT + f"/{usuario_id}", json=dados_atualizados)

        assert response.status_code == 200
        body = response.json()
        assert "message" in body
        assert body["message"] == "Registro alterado com sucesso"

    # Tenta atualizar um usuário com ID inexistente.
    # Comportamento esperado da ServeRest: cria um novo usuário (HTTP 201).
    def test_atualizar_usuario_id_inexistente_cria_novo(self):
        id_falso = "0000000000000000"
        dados = {
            "nome": "Joao Teste Put",
            "email": "usuario4@testando.qa",
            "password": "novasenha123",
            "administrador": "false",            
        }
        response = requests.put(ENDPOINT + f"/{id_falso}", json=dados)

        assert response.status_code == 201
        body = response.json()
        assert "message" in body
        assert body["message"] == "Cadastro realizado com sucesso"
        assert "_id" in body

        requests.delete(ENDPOINT + f"/{body['_id']}")

class TestExcluirUsuario:

    # Cria um usuário e em seguida o exclui via DELETE.
    # Confirma HTTP 200 e mensagem de sucesso
    def test_excluir_usuario_existente_retorna_200(self):
        dados = {
            "nome": "Joao Teste Delete Sucesso",
            "email": "usuario5@testando.qa",
            "password": "novasenha123",
            "administrador": "false",            
        }
        criacao = requests.post(ENDPOINT, json=dados)
        usuario_id = criacao.json()["_id"]

        response = requests.delete(ENDPOINT + f"/{usuario_id}")

        assert response.status_code == 200
        body = response.json()
        assert "message" in body
        assert body["message"] == "Registro excluído com sucesso"

    # Tenta excluir um usuário com ID que não existe.
    # A ServeRest retorna HTTP 200 com mensagem informando que nenhum registro foi excluído
    def test_excluir_usuario_id_inexistente_retorna_200(self):
        id_falso = "0000000000000000"
        response = requests.delete(ENDPOINT + f"/{id_falso}")

        assert response.status_code == 200
        body = response.json()
        assert "message" in body
        assert "Nenhum registro excluído" in body["message"]
