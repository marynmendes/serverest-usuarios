# Testes Automatizados — ServeRest 
 
Projeto de testes automatizados em **Python + Pytest** para a API [ServeRest](https://compassuol.serverest.dev/), cobrindo os endpoints `/usuarios`, `/login` e `/produtos`. Entrega evolutiva do Bootcamp de QA.
 
---
 
## Cenários testados (32 testes)
 
### `/usuarios` — 10 testes
 
| # | Teste | Método |
|---|-------|--------|
| U01 | Listar usuários retorna 200 | `GET /usuarios` |
| U02 | Estrutura da resposta contém `quantidade` e `usuarios` | `GET /usuarios` |
| U03 | Filtrar usuários por nome via query string retorna resultado correto |  `GET /usuarios` |
| U04 | Cadastrar usuário válido retorna 201 + `_id` | `POST /usuarios` |
| U05 | Cadastrar com email duplicado retorna 400 | `POST /usuarios` |
| U06 | Cadastrar sem campo `nome` retorna 400 | `POST /usuarios` |
| U07 | Cadastrar sem campo `email` retorna 400 | `POST /usuarios` |
| U08 | Cadastrar sem campo `password` retorna 400 | `POST /usuarios` |
| U09 | Buscar por ID válido retorna 200 e dados corretos |  `GET /usuarios/{id}` |
| U10 | Buscar por ID inexistente retorna 400 | `GET /usuarios/{id}` |
| U11 | Atualizar usuário existente retorna 200 | `PUT /usuarios/{id}` |
| U12 | PUT com ID inexistente cria novo usuário (201) | `PUT /usuarios/{id}`|
| U13 | Excluir usuário existente retorna 200 |`DELETE /usuarios/{id}` |
| U14 | Excluir ID inexistente retorna 200 com aviso |  `DELETE /usuarios/{id}` |
 
### `/login` — 5 testes
 
| # | Teste | Método |
|---|-------|--------|
| L01 | Credenciais corretas retornam 200 + token Bearer | `POST /login` |
| L02 | Senha errada retorna 401 | `POST /login` |
| L03 | Email inexistente retorna 401 | `POST /login` |
| L04 | Payload sem `email` retorna 400 | `POST /login` |
| L05 | Payload sem `password` retorna 400 | `POST /login` |
 
### `/produtos` — 13 testes
 
| # | Teste | Método |
|---|-------|--------|
| P01 | Listar produtos retorna 200 | `GET /produtos` |
| P02 | Estrutura da lista contém `quantidade` e `produtos` | `GET /produtos` |
| P03 | JSON Schema de cada produto na listagem | `GET /produtos` |
| P04 | Cadastro com token admin retorna 201 | `POST /produtos` |
| P05 | Cadastro sem token retorna 401 | `POST /produtos` |
| P06 | Nome duplicado retorna 400 | `POST /produtos` |
| P07 | Busca por ID válido retorna 200 e dados corretos | `GET /produtos/{id}` |
| P08 | JSON Schema de GET /produtos/{id} | `GET /produtos/{id}` |
| P09 | ID inexistente retorna 400 | `GET /produtos/{id}` |
| P10 | Atualização com token admin retorna 200 | `PUT /produtos/{id}` |
| P11 | Atualização sem token retorna 401 | `PUT /produtos/{id}` |
| P12 | Exclusão de produto existente retorna 200 | `DELETE /produtos/{id}` |
| P13 | Exclusão de ID inexistente retorna 200 com aviso | `DELETE /produtos/{id}` |
 
---
 
## Análise de cobertura
 
A cobertura foi calculada com base no método descrito em [Como verificar a cobertura de testes da API REST](https://medium.com/revista-dtar/como-verificar-a-cobertura-de-testes-da-api-rest-9e2f745564b), que considera **endpoints × métodos HTTP × cenários (positivo/negativo/erro)** como unidade de medição.
 
### Método de cálculo
 
```
Cobertura = (cenários testados / total de cenários mapeados) × 100
```
 
Os cenários foram mapeados a partir da documentação Swagger da ServeRest, considerando os endpoints `/usuarios`, `/login` e `/produtos`.
 
### Resultado por endpoint
 
| Endpoint | Cenários mapeados | Cenários testados | Cobertura |
|----------|:-----------------:|:-----------------:|:---------:|
| `GET /usuarios` | 3 | 3 | 100% |
| `POST /usuarios` | 4 | 4 | 100% |
| `GET /usuarios/{id}` | 2 | 2 | 100% |
| `PUT /usuarios/{id}` | 2 | 2 | 100% |
| `DELETE /usuarios/{id}` | 2 | 2 | 100% |
| `POST /login` | 5 | 5 | 100% |
| `GET /produtos` | 3 | 3 | 100% |
| `POST /produtos` | 3 | 3 | 100% |
| `GET /produtos/{id}` | 3 | 3 | 100% |
| `PUT /produtos/{id}` | 2 | 2 | 100% |
| `DELETE /produtos/{id}` | 2 | 2 | 100% |
| **Total** | **32** | **32** | **100%** |
 
> **Cobertura total atingida: 100%**
 
### O que ficou fora e por quê
 
| Cenário | Motivo |
|---------|--------|
| Endpoint `/carrinhos` | Fora do escopo definido para esta entrega |
| Testes de performance e segurança | Exigem ferramentas específicas (k6, OWASP ZAP) fora do escopo do bootcamp |
 
---
 
## Como rodar
 
### Pré-requisitos
 
- Python 3.8+
- pip
- Conexão com internet
### 1. Clone o repositório
 
```bash
git clone https://github.com/marynmendes/serverest-usuarios.git
cd serverest-usuarios
```
 
### 2. Crie e ative o ambiente virtual
 
```bash
# Linux / macOS
python3 -m venv .venv && source .venv/bin/activate
 
# Windows
python -m venv .venv && .venv\Scripts\activate
```
 
### 3. Instale as dependências
 
```bash
pip install -r requirements.txt
```
 
### 4. Execute os testes
 
```bash
# Todos os testes
pytest
 
# Apenas um arquivo
pytest tests/test_login.py -v
 
# Com relatório HTML
pytest --html=report.html --self-contained-html
```
 
---
 
## ⚙️ CI/CD — GitHub Actions
 
Os testes rodam automaticamente a cada push na branch `main`. O relatório HTML é salvo como artefato na aba **Actions** do repositório.
 
---
 
## 🌐 API utilizada
 
- **URL base**: `https://compassuol.serverest.dev`
- **Endpoints testados**: `/usuarios`, `/login`, `/produtos`