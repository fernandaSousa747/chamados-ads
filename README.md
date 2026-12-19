# chamados-ads
# API de Chamados de Suporte

**Estudante:** MARIA FERNANDA SOUSA SILVA

**Matrícula:** 2025019580

## Objetivo

API de chamados de suporte feita com Python e Flask, usando uv para gerenciar o ambiente e as dependências. Nesta etapa a API realiza o CRUD completo de chamados (cadastrar, listar, consultar, atualizar e excluir) e conta com documentação interativa feita com Flasgger (Swagger 2.0). Os dados ficam armazenados em memória e são perdidos ao reiniciar o servidor.

## Instalação das dependências

```
uv sync --locked
```

## Como executar

```
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endpoints

| Método | Rota | Descrição | Resposta de sucesso |
|--------|------|-----------|---------------------|
| GET | `/` | Confirma que a API está funcionando | 200 |
| POST | `/chamados` | Cadastra um novo chamado | 201 |
| GET | `/chamados` | Lista todos os chamados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador | 200 (ou 404 se não existir) |
| PUT | `/chamados/{id}` | Atualiza um chamado existente | 200 (ou 404 se não existir) |
| DELETE | `/chamados/{id}` | Remove um chamado | 204 (ou 404 se não existir) |

### Rota inicial

`GET /` retorna status `200` e:

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### Cadastrar um chamado

`POST /chamados`

Exemplo de requisição:

```
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}'
```

Resposta esperada: status `201` e corpo JSON:

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

### Listar chamados

`GET /chamados` retorna status `200` e um array JSON com todos os chamados. Quando não há chamados, retorna `[]`.

### Consultar chamado por identificador

`GET /chamados/{id}` retorna status `200` e o chamado correspondente. Se o identificador não existir, retorna status `404` e:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

### Atualizar um chamado

`PUT /chamados/{id}` recebe todos os campos editáveis e retorna status `200` com o chamado atualizado. O `id` é preservado. Se o identificador não existir, retorna status `404`.

Exemplo de requisição:

```
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "Problema resolvido após trocar o cabo de rede.", "solicitante": "Ana", "status": "em andamento", "prioridade": "alta"}'
```

### Excluir um chamado

`DELETE /chamados/{id}` remove o chamado e retorna status `204`, sem corpo. Se o identificador não existir, retorna status `404` e a mensagem `{"mensagem": "Chamado não encontrado"}`.

## Documentação da API

Com o servidor em execução, a documentação interativa (Swagger UI) fica em:

- `http://localhost:5000/apidocs/`

A especificação em JSON fica em:

- `http://localhost:5000/apispec_1.json`

## Testes

O roteiro de testes manuais e seus resultados estão em [TESTES.md](TESTES.md).


# chamados-ads
# API de Chamados de Suporte

**Estudante:** MARIA FERNANDA SOUSA SILVA

**Matrícula:** 2025019580

## Objetivo

API de chamados de suporte feita com Python e Flask, usando uv para gerenciar o ambiente e as dependências. Nesta etapa a API realiza o CRUD completo de chamados (cadastrar, listar, consultar, atualizar e excluir) com persistência em SQLite, e conta com documentação interativa feita com Flasgger (Swagger 2.0).

## Requisitos

- Python 3.14 ou superior
- [uv](https://docs.astral.sh/uv/) instalado

O módulo `sqlite3` já vem com o Python, então não há nada extra para instalar.

## Instalação das dependências

Depois de clonar o repositório, dentro da pasta do projeto:

```
uv sync --locked
```

## Inicializar o banco de dados

O banco é um arquivo local em `instance/chamados.sqlite`, criado a partir do `schema.sql`. Esse arquivo não vai para o Git. Para criá-lo:

```
uv run flask --app app init-db
```

O comando usa `CREATE TABLE IF NOT EXISTS`. Por isso pode ser executado de novo sem apagar os registros de um banco que já foi inicializado.

## Como executar

```
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Observação para Windows: se o Controle Inteligente de Aplicativos bloquear o `flask.exe`, use `python -m flask` no lugar de `flask`:

```
uv run python -m flask --app app init-db
uv run python -m flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação da API

Com o servidor em execução, a documentação interativa (Swagger UI) fica em:

- `http://localhost:5000/apidocs/`

A especificação em JSON fica em:

- `http://localhost:5000/apispec_1.json`

## Endpoints

| Método | Rota | Descrição | Resposta de sucesso |
|--------|------|-----------|---------------------|
| GET | `/` | Confirma que a API está funcionando | 200 |
| POST | `/chamados` | Cadastra um novo chamado | 201 (ou 400 se os dados forem inválidos) |
| GET | `/chamados` | Lista todos os chamados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador | 200 (ou 404 se não existir) |
| PUT | `/chamados/{id}` | Atualiza um chamado existente | 200 (ou 400 / 404) |
| DELETE | `/chamados/{id}` | Remove um chamado | 204 (ou 404 se não existir) |

Os chamados têm os campos `id`, `titulo`, `descricao`, `solicitante`, `prioridade` e `status`. O `id` é gerado pelo banco, e o status inicial é `aberto`.

### Cadastrar um chamado

`POST /chamados`

Exemplo de JSON enviado:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resposta esperada: status `201` e o chamado criado:

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

Se algum campo estiver ausente, vazio ou não for texto, a resposta é `400` com uma mensagem JSON.

### Listar chamados

`GET /chamados` retorna status `200` e um array JSON com todos os chamados, em ordem de id. Quando não há chamados, retorna `[]`.

### Consultar chamado por identificador

`GET /chamados/{id}` retorna status `200` e o chamado correspondente. Se o identificador não existir, retorna status `404` e:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

### Atualizar um chamado

`PUT /chamados/{id}` recebe todos os campos editáveis, preserva o `id` e retorna status `200` com o chamado atualizado. Se o identificador não existir, retorna `404`. Se os dados forem inválidos, retorna `400`.

Exemplo de JSON enviado:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "Problema resolvido após trocar o cabo de rede.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em andamento"
}
```

### Excluir um chamado

`DELETE /chamados/{id}` remove o chamado do banco e retorna status `204`, sem corpo. Se o identificador não existir, retorna status `404` e a mensagem `{"mensagem": "Chamado não encontrado"}`.

## Estrutura do projeto

- `app.py`: rotas da API e documentação Flasgger
- `db.py`: conexão com o SQLite e comando `init-db`
- `schema.sql`: estrutura da tabela de chamados
- `instance/`: pasta do banco local (ignorada pelo Git)

## Testes

O roteiro de testes manuais e seus resultados estão em [TESTES.md](TESTES.md).