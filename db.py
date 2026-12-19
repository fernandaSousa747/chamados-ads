import os
import sqlite3

import click
from flask import current_app, g


def get_db():
    # Abre a conexão uma vez por requisição e guarda em "g"
    if "db" not in g:
        g.db = sqlite3.connect(
            os.path.join(current_app.instance_path, "chamados.sqlite")
        )
        # Permite acessar as colunas pelo nome, como linha["titulo"]
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    # O Flask chama esta função ao terminar cada requisição
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    # Cria a pasta instance/ se ela não existir
    os.makedirs(current_app.instance_path, exist_ok=True)
    db = get_db()
    with current_app.open_resource("schema.sql") as arquivo:
        db.executescript(arquivo.read().decode("utf-8"))


@click.command("init-db")
def init_db_command():
    init_db()
    click.echo("Banco inicializado.")


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)