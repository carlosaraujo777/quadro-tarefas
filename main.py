from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Tarefa(BaseModel):
    titulo: str
    concluida: bool = False

tarefas = []

@app.get("/")
def inicio():
    return {"mensagem": "API do Quadro de Tarefas rodando! 🚀"}

@app.get("/tarefas")
def listar_tarefas():
    return tarefas

@app.post("/tarefas")
def criar_tarefa(tarefa: Tarefa):
    tarefas.append(tarefa)
    return {"mensagem": "Tarefa adicionada!", "tarefa": tarefa}

@app.put("/tarefas/{indice}")
def alternar_concluida(indice: int):
    if indice < 0 or indice >= len(tarefas):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    tarefas[indice].concluida = not tarefas[indice].concluida
    return tarefas[indice]

@app.delete("/tarefas/{indice}")
def apagar_tarefa(indice: int):
    if indice < 0 or indice >= len(tarefas):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    removida = tarefas.pop(indice)
    return {"mensagem": "Tarefa removida!", "tarefa": removida}