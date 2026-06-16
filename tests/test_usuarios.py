import requests
import uuid
from tests.conftest import BASE_URL, email_unico

ENDPOINT = f"{BASE_URL}/usuarios"

class TestListarUsuarios:

    def test_listar_usuarios_retorna_status_200(self):
        # Verifica que GET /usuarios responde com HTTP 200 OK. Garante que o endpoint está acessível e funcional.
        response = requests.get(ENDPOINT)
        assert response.status_code == 200

    def test_listar_usuarios_retorna_estrutura_correta(self):
        # Valida que o corpo da resposta contém os campos 'quantidade' (int) e 'usuarios' (lista), conforme o contrato da API.
        response = requests.get(ENDPOINT)
        body = response.json()

        assert "quantidade" in body, "Campo 'quantidade' ausente na resposta"
        assert "usuarios" in body, "Campo 'usuarios' ausente na resposta"
        assert isinstance(body["quantidade"], int)
        assert isinstance(body["usuarios"], list)

    def test_listar_usuarios_filtro_por_nome(self, usuario_cadastrado):
        # Verifica que é possível filtrar usuários por nome via query string. Usa a fixture para garantir que o usuário buscado existe na base, e confirma que ele aparece no resultado do filtro.
        nome = usuario_cadastrado["nome"]
        response = requests.get(ENDPOINT, params={"nome": nome})

        assert response.status_code == 200
        body = response.json()
        assert body["quantidade"] >= 1
        assert any(u["nome"] == nome for u in body["usuarios"])

class TestCadastrarUsuario:

    def test_cadastrar_usuario_valido_retorna_status_201(self):
        # Cadastra um usuário com todos os campos válidos e confirma HTTP 201 Created. Usa email dinâmico via UUID para evitar conflito com execuções anteriores.
        # Verifica que a resposta contém a mensagem de sucesso e o '_id' gerado. Faz limpeza do usuário ao final via teardown manual.
        dados = {
            "nome": "Usuario Teste QA",
            "email": email_unico(),
            "password": "teste123",
            "administrador": "false",
        }
        response = requests.post(ENDPOINT, json=dados)

        assert response.status_code == 201
        body = response.json()
        assert "message" in body
        assert "_id" in body
        assert body["message"] == "Cadastro realizado com sucesso"

        requests.delete(f"{ENDPOINT}/{body['_id']}")

    def test_cadastrar_usuario_email_duplicado_retorna_400(self, usuario_cadastrado):
        # Tenta cadastrar um segundo usuário reutilizando o email da fixture. A API deve rejeitar com HTTP 400 e informar que o email já está em uso. O uso da fixture garante que o email duplicado realmente existe na base.
        dados_duplicados = {
            "nome": "Outro Nome",
            "email": usuario_cadastrado["email"],
            "password": "outrasenha",
            "administrador": "false",
        }
        response = requests.post(ENDPOINT, json=dados_duplicados)

        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert "já está sendo usado" in body["message"]

    def test_cadastrar_usuario_sem_nome_retorna_400(self):
        # Envia o payload sem o campo 'nome', que é obrigatório. A API deve retornar HTTP 400 apontando o campo ausente.
        dados_incompletos = {
            "email": email_unico(),
            "password": "teste123",
            "administrador": "false",
        }
        response = requests.post(ENDPOINT, json=dados_incompletos)

        assert response.status_code == 400
        body = response.json()
        assert "nome" in body

    def test_cadastrar_usuario_sem_email_retorna_400(self):
        # Envia o payload sem o campo 'email', que é obrigatório. A API deve retornar HTTP 400 apontando o campo ausente.
        dados_incompletos = {
            "nome": "Usuario Sem Email",
            "password": "teste123",
            "administrador": "false",
        }
        response = requests.post(ENDPOINT, json=dados_incompletos)

        assert response.status_code == 400
        body = response.json()
        assert "email" in body

    def test_cadastrar_usuario_sem_password_retorna_400(self):
        # Envia o payload sem o campo 'password', que é obrigatório. A API deve retornar HTTP 400 apontando o campo ausente.
        dados_incompletos = {
            "nome": "Usuario Sem Senha",
            "email": email_unico(),
            "administrador": "false",
        }
        response = requests.post(ENDPOINT, json=dados_incompletos)

        assert response.status_code == 400
        body = response.json()
        assert "password" in body

class TestBuscarUsuarioPorId:

    def test_buscar_usuario_por_id_valido_retorna_status_200(self, usuario_cadastrado):
        # Busca um usuário pelo '_id' retornado pela fixture e confirma HTTP 200. Valida que os dados da resposta correspondem exatamente ao usuário criado, sem depender de IDs fixos que podem deixar de existir na API.
        usuario_id = usuario_cadastrado["id"]
        response = requests.get(f"{ENDPOINT}/{usuario_id}")

        assert response.status_code == 200
        body = response.json()
        assert body["_id"] == usuario_id
        assert body["nome"] == usuario_cadastrado["nome"]
        assert body["email"] == usuario_cadastrado["email"]

    def test_buscar_usuario_id_inexistente_retorna_400(self):
        # Tenta buscar um usuário com um ID que não existe na base. A API deve retornar HTTP 400 com mensagem de erro adequada.
        id_falso = "0000000000000000"
        response = requests.get(f"{ENDPOINT}/{id_falso}")

        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert "não encontrado" in body["message"]

class TestAtualizarUsuario:

    def test_atualizar_usuario_existente_retorna_200(self, usuario_cadastrado):
        # Atualiza os dados de um usuário existente via PUT usando o ID da fixture. Usa email dinâmico nos dados atualizados para evitar conflito. Confirma HTTP 200 e mensagem de sucesso na resposta.
        usuario_id = usuario_cadastrado["id"]
        dados_atualizados = {
            "nome": f"Nome Atualizado {uuid.uuid4().hex[:6]}",
            "email": email_unico(),
            "password": "novasenha123",
            "administrador": "false",
        }
        response = requests.put(f"{ENDPOINT}/{usuario_id}", json=dados_atualizados)

        assert response.status_code == 200
        body = response.json()
        assert "message" in body
        assert body["message"] == "Registro alterado com sucesso"

    def test_atualizar_usuario_id_inexistente_cria_novo(self):
        # Tenta atualizar um usuário com ID inexistente. Comportamento documentado da ServeRest: cria um novo usuário (HTTP 201). Usa email dinâmico e faz limpeza do registro criado ao final.
        id_falso = "0000000000000000"
        dados = {
            "nome": f"Usuario Novo Via Put {uuid.uuid4().hex[:6]}",
            "email": email_unico(),
            "password": "novasenha123",
            "administrador": "false",
        }
        response = requests.put(f"{ENDPOINT}/{id_falso}", json=dados)

        assert response.status_code == 201
        body = response.json()
        assert "message" in body
        assert body["message"] == "Cadastro realizado com sucesso"
        assert "_id" in body

        requests.delete(f"{ENDPOINT}/{body['_id']}")

class TestExcluirUsuario:

    def test_excluir_usuario_existente_retorna_200(self):
        # Cria um usuário com email dinâmico e em seguida o exclui via DELETE. Não usa a fixture usuario_cadastrado para evitar conflito no teardown
        # automático (o usuário já estaria excluído quando a fixture tentasse removê-lo). Confirma HTTP 200 e mensagem de sucesso.
        dados = {
            "nome": f"Usuario Para Deletar {uuid.uuid4().hex[:6]}",
            "email": email_unico(),
            "password": "novasenha123",
            "administrador": "false",
        }
        criacao = requests.post(ENDPOINT, json=dados)
        assert criacao.status_code == 201
        usuario_id = criacao.json()["_id"]

        response = requests.delete(f"{ENDPOINT}/{usuario_id}")

        assert response.status_code == 200
        body = response.json()
        assert "message" in body
        assert body["message"] == "Registro excluído com sucesso"

    def test_excluir_usuario_id_inexistente_retorna_200(self):
        # Tenta excluir um usuário com ID que não existe na base. A ServeRest retorna HTTP 200 com mensagem informando que nenhum registro foi excluído — comportamento idempotente da API.
        id_falso = "0000000000000000"
        response = requests.delete(f"{ENDPOINT}/{id_falso}")

        assert response.status_code == 200
        body = response.json()
        assert "message" in body
        assert "Nenhum registro excluído" in body["message"]