from fastapi import FastAPI
import random
import string

app = FastAPI(
    title="Gerador de Senhas API",
    description="API simples para gerar senhas seguras",
    version="1.0.0")

@app.get("/senha")
def gerar_senha(tamanho: int = 12):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = "".join(random.choice(caracteres) for _ in range(tamanho))
    return {"senha_gerada": senha}