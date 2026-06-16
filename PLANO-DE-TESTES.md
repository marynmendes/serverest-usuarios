# 📋 Plano de Testes — ServeRest API

**Versão:** 2.0  
**Data:** Junho/2025   
**Repositório:** https://github.com/marynmendes/serverest-usuarios

---

## 1. Objetivo

Validar o comportamento funcional dos endpoints `/usuarios`, `/login` e `/produtos` da API ServeRest, garantindo que as respostas de sucesso e de erro estejam de acordo com o contrato esperado da API — verificando status codes, estrutura do JSON e regras de negócio.

---

## 2. Estratégia

| Aspecto | Decisão |
|---------|---------|
| **Tipo de teste** | Testes de API (caixa-preta / contrato) |
| **Camada** | HTTP — chamadas diretas aos endpoints REST |
| **Ferramentas** | Python 3.8+, Pytest, Requests, pytest-html |
| **Ambiente** | API online pública: `https://compassuol.serverest.dev` |
| **Dados** | Emails e nomes dinâmicos via UUID para evitar conflitos |
| **Isolamento** | Fixtures com setup/teardown; cada teste gerencia seu próprio estado |

---

## 3. Escopo

### Coberto

| Endpoint | Métodos cobertos |
|----------|-----------------|
| `/usuarios` | GET (listar, filtrar, buscar por ID), POST, PUT, DELETE |
| `/login` | POST (sucesso, senha errada, email inexistente, campos ausentes) |
| `/produtos` | GET (listar, buscar por ID), POST (com/sem token), PUT, DELETE |

### Fora do escopo (justificativa)

| Endpoint | Motivo da exclusão |
|----------|--------------------|
| `/carrinhos` | Fora do escopo definido para esta entrega |
| Testes de carga/performance | Ferramentas específicas (k6, Locust) não foram configuradas |
| Testes de segurança (SQLi, XSS) | Fora do escopo do bootcamp |
| Testes de contrato com schema externo (OpenAPI) | Implementado manualmente via JSON Schema nos extras |

---

## 4. Cenários por endpoint

### 4.1 `/usuarios`

| ID | Cenário | Tipo | Prioridade |
|----|---------|------|------------|
| U01 | Listar usuários retorna 200 | Positivo | Alta |
| U02 | Estrutura da resposta contém `quantidade` e `usuarios` | Contrato | Alta |
| U03 | Filtrar usuários por nome via query string retorna resultado correto | Positivo | Média |
| U04 | Cadastrar usuário válido retorna 201 + `_id` | Positivo | Alta |
| U05 | Cadastrar com email duplicado retorna 400 | Negativo | Alta |
| U06 | Cadastrar sem campo `nome` retorna 400 | Negativo | Alta |
| U07 | Cadastrar sem campo `email` retorna 400 | Negativo | Alta |
| U08 | Cadastrar sem campo `password` retorna 400 | Negativo | Alta |
| U09 | Buscar por ID válido retorna 200 e dados corretos | Positivo | Alta |
| U10 | Buscar por ID inexistente retorna 400 | Negativo | Média |
| U11 | Atualizar usuário existente retorna 200 | Positivo | Alta |
| U12 | PUT com ID inexistente cria novo usuário (201) | Comportamento | Média |
| U13 | Excluir usuário existente retorna 200 | Positivo | Alta |
| U14 | Excluir ID inexistente retorna 200 com aviso | Comportamento | Baixa |

### 4.2 `/login`

| ID | Cenário | Tipo | Prioridade |
|----|---------|------|------------|
| L01 | Login com credenciais corretas retorna 200 + token | Positivo | Alta |
| L02 | Login com senha errada retorna 401 | Negativo | Alta |
| L03 | Login com email inexistente retorna 401 | Negativo | Alta |
| L04 | Login sem campo `email` retorna 400 | Negativo | Média |
| L05 | Login sem campo `password` retorna 400 | Negativo | Média |

### 4.3 `/produtos`

| ID | Cenário | Tipo | Prioridade |
|----|---------|------|------------|
| P01 | Listar produtos retorna 200 | Positivo | Alta |
| P02 | Estrutura da lista contém `quantidade` e `produtos` | Contrato | Alta |
| P03 | Estrutura de cada produto tem campos obrigatórios (JSON Schema) | Contrato | Alta |
| P04 | Cadastrar produto com token admin retorna 201 | Positivo | Alta |
| P05 | Cadastrar produto sem token retorna 401 | Negativo | Alta |
| P06 | Cadastrar produto com nome duplicado retorna 400 | Negativo | Média |
| P07 | Buscar produto por ID válido retorna 200 e dados corretos | Positivo | Alta |
| P08 | Validar JSON Schema de GET /produtos/{id} | Contrato | Média |
| P09 | Buscar produto por ID inexistente retorna 400 | Negativo | Média |
| P10 | Atualizar produto existente retorna 200 | Positivo | Alta |
| P11 | Atualizar produto sem token retorna 401 | Negativo | Alta |
| P12 | Excluir produto existente retorna 200 | Positivo | Alta |
| P13 | Excluir produto com ID inexistente retorna 200 com aviso | Comportamento | Baixa |

---

## 5. Critérios de qualidade

Um teste é considerado **pronto** quando:

- [ ] Nome descritivo que explica o cenário sem abrir o código
- [ ] Possui docstring explicando o que valida e por quê
- [ ] Verifica o **status code** HTTP
- [ ] Verifica ao menos um **campo da resposta** (estrutura + valor)
- [ ] É **independente** — não depende de outro teste ter rodado antes
- [ ] Faz **limpeza dos dados** criados (delete no teardown)
- [ ] Usa **email/nome dinâmico** quando cria dados novos

---

## 6. Histórico de evolução

| Versão | O que mudou |
|--------|-------------|
| 1.0 | 10 testes para `/usuarios` (Semana 3) |
| 2.0 | Adicionados testes de `/login` e `/produtos`, fixtures compartilhadas via `conftest.py`, JSON Schema (Extra 1), GitHub Actions (Extra 2), análise de cobertura, `test_usuarios.py` refatorado: emails e nomes dinâmicos via UUID, fixture `usuario_cadastrado` em todos os cenários aplicáveis, remoção de IDs fixos, adição de teste de filtro por nome e validação de campos obrigatórios ausentes (nome, email, password) |