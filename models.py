from sqlalchemy import Column, Integer, Float, String, Boolean, DateTime
from sqlalchemy.sql import func
from database import Base

class Proposta(Base):
    __tablename__ = "propostas"

    id = Column(Integer, primary_key=True, index=True)
    horas_captura = Column(Float)
    horas_edicao = Column(Float)
    nivel = Column(Integer)
    distancia = Column(String)
    urgencia = Column(Boolean)
    trabalho_chato = Column(Boolean)
    valor_final = Column(Float)
    criado_em = Column(DateTime, server_default=func.now())