from flask import Flask, request
from flasgger import Swagger

from db import get_db, init_app

app = Flask(__name__)
swagger = Swagger(app)
init_app(app)

CAMPOS_CADASTRO = ["titulo", "descricao", "solicitante", "prioridade"]
CAMPOS_ATUALIZACAO = ["titulo", "descricao", "solicitante", "prioridade", "status"]


def validar(dados, campos):
    """Retorna uma mensagem de erro se o JSON for inválido; senão, None."""
    if not isinstance(dados, dict):
        return "O corpo da requisição deve ser um objeto JSON"
    for campo in campos:
        valor = dados.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo '{campo}' é obrigatório e deve ser um texto não vazio"
    return None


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
        description: Chamado criado, com id gerado pelo banco e status inicial "aberto"
      400:
        description: Dados inválidos (campo ausente, vazio ou que não é texto)
    """
    dados = request.get_json(silent=True)

    erro = validar(dados, CAMPOS_CADASTRO)
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade) "
            "VALUES (?, ?, ?, ?)",
            (
                dados["titulo"],
                dados["descricao"],
                dados["solicitante"],
                dados["prioridade"],
            ),
        )

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()

    return dict(chamado), 201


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
    db = get_db()
    linhas = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()

    return [dict(linha) for linha in linhas], 200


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
    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?", (id,)
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200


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
            - prioridade
            - status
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
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em andamento
    responses:
      200:
        description: Chamado atualizado (o id é preservado)
      400:
        description: Dados inválidos (campo ausente, vazio ou que não é texto)
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)

    erro = validar(dados, CAMPOS_ATUALIZACAO)
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "UPDATE chamados "
            "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? "
            "WHERE id = ?",
            (
                dados["titulo"],
                dados["descricao"],
                dados["solicitante"],
                dados["prioridade"],
                dados["status"],
                id,
            ),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?", (id,)
    ).fetchone()

    return dict(chamado), 200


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
    db = get_db()
    with db:
        cursor = db.execute("DELETE FROM chamados WHERE id = ?", (id,))

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    return "", 204