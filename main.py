from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
import models
from database import SessionLocal, engine
from motor import calcular

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Calculógrafo API")

class PropostaSchema(BaseModel):
    horas_captura: float
    horas_edicao: float
    nivel: int
    distancia: str
    urgencia: bool
    trabalho_chato: bool

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def raiz():
    return {"mensagem": "Calculógrafo API no ar"}

@app.post("/orcamento")
def calcular_orcamento(proposta: PropostaSchema):
    valor = calcular(
        proposta.horas_captura,
        proposta.horas_edicao,
        proposta.nivel,
        proposta.distancia,
        proposta.urgencia,
        proposta.trabalho_chato
    )
    return {"valor_sugerido": valor}

@app.post("/propostas")
def salvar_proposta(proposta: PropostaSchema, db: Session = Depends(get_db)):
    valor = calcular(
        proposta.horas_captura,
        proposta.horas_edicao,
        proposta.nivel,
        proposta.distancia,
        proposta.urgencia,
        proposta.trabalho_chato
    )
    nova = models.Proposta(
        horas_captura=proposta.horas_captura,
        horas_edicao=proposta.horas_edicao,
        nivel=proposta.nivel,
        distancia=proposta.distancia,
        urgencia=proposta.urgencia,
        trabalho_chato=proposta.trabalho_chato,
        valor_final=valor
    )
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova

@app.get("/propostas")
def listar_propostas(db: Session = Depends(get_db)):
    return db.query(models.Proposta).all()

@app.get("/propostas/{id}")
def buscar_proposta(id: int, db: Session = Depends(get_db)):
    proposta = db.query(models.Proposta).filter(models.Proposta.id == id).first()
    if not proposta:
        raise HTTPException(status_code=404, detail="proposta não encontrada")
    return proposta