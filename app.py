from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app)

# "Banco de dados" em memória: uma lista de dicionários
chamados = []
proximo_id = 1


@app.get("/")
def inicio():
    """
    Confirma que a API está funcionando
    ---
    tags:
      - Geral
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }


@app.post("/chamados")
def cadastrar_chamado():
    """
    Cadastra um novo chamado
    ---
    tags:
      - Chamados
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado, com id gerado e status inicial "aberto"
    """
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista todos os chamados
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Array com todos os chamados (vazio se não houver nenhum)
        schema:
          type: array
          items:
            type: object
    """
    return chamados, 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    """
    Consulta um chamado pelo identificador
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """
    Atualiza os dados de um chamado existente
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: Problema resolvido após trocar o cabo de rede.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado (o id é preservado)
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """
    Remove um chamado
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      204:
        description: Chamado removido (sem corpo na resposta)
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            chamados.remove(chamado)
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404