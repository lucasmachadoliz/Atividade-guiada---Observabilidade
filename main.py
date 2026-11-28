from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from loguru import logger
import time

app = FastAPI()

Instrumentator().instrument(app).expose(app)


@app.middleware("http")
async def log_requests(request, call_next):
    inicio = time.time()
    response = await call_next(request)
    duracao = time.time() - inicio
    logger.info(f"{request.method} {request.url.path} -> {response.status_code} ({duracao:.3f}s)")
    return response


itens = {1: "caneta", 2: "caderno"}


@app.get("/")
def raiz():
    return {"status": "ok"}


@app.get("/itens/{item_id}")
def pegar_item(item_id: int):
    if item_id not in itens:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return {"id": item_id, "nome": itens[item_id]}


@app.get("/erro")
def erro():
    raise HTTPException(status_code=500, detail="Erro de teste")