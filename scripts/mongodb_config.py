import os
from contextlib import contextmanager
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

RAIZ = Path(__file__).resolve().parents[1]


@contextmanager
def abrir_pacientes():
    load_dotenv(RAIZ / ".env")
    uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
    base = os.getenv("MONGODB_DATABASE", "SaludDigital_2026")

    with MongoClient(uri, serverSelectionTimeoutMS=5_000) as cliente:
        cliente.admin.command("ping")
        yield cliente[base]["pacientes"]
