# 🧪 Testes Automatizados — ServeRest `/usuarios`

[![ServeRest](https://img.shields.io/badge/API-ServeRest-blueviolet)](https://compassuol.serverest.dev/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Pytest](https://img.shields.io/badge/Pytest-8.x-green)](https://docs.pytest.org/)

Projeto de testes automatizados em **Python + Pytest** para o endpoint `/usuarios` da API [ServeRest](https://compassuol.serverest.dev/). Criado como entrega do curso de QA.

---

## 📁 Estrutura do projeto

```
serverest-pytest-usuarios/
├── tests
|   ├── test_usuarios.py   # 10 testes do endpoint /usuarios
├── requirements.txt   # Dependências
└── README.md
```

---

## ✅ Cenários testados (10 testes)

| # | Classe | Teste | Método HTTP |
|---|--------|-------|-------------|
| 1 | `TestListarUsuarios` | Lista usuários e verifica retorno 200 | `GET /usuarios` |
| 2 | `TestListarUsuarios` | Valida estrutura da resposta (`quantidade` + `usuarios`) | `GET /usuarios` |
| 3 | `TestCadastrarUsuario` | Cadastro válido retorna 201 e `_id` | `POST /usuarios` |
| 4 | `TestCadastrarUsuario` | Email duplicado retorna 400 com mensagem de erro | `POST /usuarios` |
| 5 | `TestBuscarUsuarioPorId` | Busca por ID válido retorna 200 e dados corretos | `GET /usuarios/{id}` |
| 6 | `TestBuscarUsuarioPorId` | ID inexistente retorna 400 com mensagem de erro | `GET /usuarios/{id}` |
| 7 | `TestAtualizarUsuario` | Atualização de usuário existente retorna 200 | `PUT /usuarios/{id}` |
| 8 | `TestAtualizarUsuario` | PUT com ID inexistente cria novo usuário (201) | `PUT /usuarios/{id}` |
| 9 | `TestExcluirUsuario` | Exclusão de usuário existente retorna 200 | `DELETE /usuarios/{id}` |
| 10 | `TestExcluirUsuario` | Exclusão de ID inexistente retorna 200 com aviso | `DELETE /usuarios/{id}` |

---

## 🚀 Como rodar

### Pré-requisitos

- Python 3.8 ou superior
- `pip` instalado
- Conexão com a internet (os testes rodam contra a API online)

### 1. Clone o repositório

```bash
git clone https://github.com/marynmendes/serverest-usuarios.git
cd serverest-usuarios
```

### 2. Crie e ative um ambiente virtual (recomendado)

```bash
# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute os testes

```bash
# Todos os testes com saída detalhada
pytest test_usuarios.py -v
```

### Saída esperada

```
test_usuarios.py::TestListarUsuarios::test_listar_usuarios_retorna_status_200 PASSED
test_usuarios.py::TestListarUsuarios::test_listar_usuarios_retorna_estrutura_correta PASSED
test_usuarios.py::TestCadastrarUsuario::test_cadastrar_usuario_valido_retorna_status_201 PASSED
test_usuarios.py::TestCadastrarUsuario::test_cadastrar_usuario_email_duplicado_retorna_400 PASSED
test_usuarios.py::TestBuscarUsuarioPorId::test_buscar_usuario_por_id_valido_retorna_status_200 PASSED
test_usuarios.py::TestBuscarUsuarioPorId::test_buscar_usuario_id_inexistente_retorna_400 PASSED
test_usuarios.py::TestAtualizarUsuario::test_atualizar_usuario_existente_retorna_200 PASSED
test_usuarios.py::TestAtualizarUsuario::test_atualizar_usuario_id_inexistente_cria_novo PASSED
test_usuarios.py::TestExcluirUsuario::test_excluir_usuario_existente_retorna_200 PASSED
test_usuarios.py::TestExcluirUsuario::test_excluir_usuario_id_inexistente_retorna_200 PASSED

10 passed in X.XXs
```

---

## 🌐 API utilizada

- **URL base**: `https://compassuol.serverest.dev`
- **Endpoint testado**: `/usuarios`