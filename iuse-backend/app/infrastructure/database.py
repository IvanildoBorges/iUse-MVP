import sqlite3
from pathlib import Path

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
        g.db.execute("PRAGMA busy_timeout = 5000")
    return g.db


def close_db(error=None):
    database = g.pop("db", None)
    if database is not None:
        database.close()


def initialize_database(app):
    database_path = Path(app.config["DATABASE"])
    if str(database_path) != ":memory:":
        database_path.parent.mkdir(parents=True, exist_ok=True)

    schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
    with app.app_context():
        database = get_db()
        database.executescript(schema)
        database.commit()


def register_database(app):
    app.teardown_appcontext(close_db)
    initialize_database(app)
