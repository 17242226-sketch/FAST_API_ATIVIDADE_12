from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional

# Redirecionamos a documentação padrão diretamente para a raiz (/)
app = FastAPI(
    title="CRUD Direto na Interface",
    docs_url="/"
)

# Modelo de dados usando Pydantic para validação (Sem dados pré-preenchidos)
class Item(BaseModel):
    id: Optional[int] = None
    nome: str = Field(..., min_length=1)
    preco: float = Field(..., gt=0)

# Banco de dados simulado em memória (Inicia completamente vazio)
db_itens: List[Item] = []
id_contador = 1

# --- OPERAÇÕES DO CRUD ---

# 1. CREATE
@app.post("/", response_model=Item, status_code=201, tags=["CRUD"])
def criar_item(item: Item):
    global id_contador
    item.id = id_contador
    db_itens.append(item)
    id_contador += 1
    return item

# 2. READ ALL
@app.get("/itens", response_model=List[Item], tags=["CRUD"])
def listar_todos_os_itens():
    return db_itens

# 3. READ BY ID
@app.get("/{item_id}", response_model=Item, tags=["CRUD"])
def obter_item_por_id(item_id: int):
    for item in db_itens:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item não encontrado")

# 4. UPDATE
@app.put("/{item_id}", response_model=Item, tags=["CRUD"])
def atualizar_item(item_id: int, item_atualizado: Item):
    for index, item in enumerate(db_itens):
        if item.id == item_id:
            item_atualizado.id = item_id
            db_itens[index] = item_atualizado
            return item_atualizado
    raise HTTPException(status_code=404, detail="Item não encontrado")

# 5. DELETE
@app.delete("/{item_id}", status_code=204, tags=["CRUD"])
def deletar_item(item_id: int):
    for index, item in enumerate(db_itens):
        if item.id == item_id:
            db_itens.pop(index)
            return
    raise HTTPException(status_code=404, detail="Item não encontrado")