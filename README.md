# Calculógrafo API

Precificar trabalho fotográfico é, via de regra, um exercício de chute. O Calculógrafo existe para mudar isso.

Uma API REST que transforma um processo intuitivo em cálculo racional e padronizado — eliminando subvalorização e supercobrança no mercado fotográfico freelancer.

---

## Como funciona

O coração do sistema é um motor de modificadores em cascata. A partir de um valor-hora base, regras de negócio reais do mercado fotográfico ajustam o valor progressivamente:

- Horas de campo (captura) e horas de ateliê (edição) têm pesos diferentes
- Nível de inserção no mercado local calibra o valor-hora base (escala 0–10)
- Distância até o local aplica acréscimo logístico (P / M / G)
- Urgência na entrega tem custo
- Trabalho chato também tem custo
- Um teto de segurança evita que a combinação de fatores gere um número fora da realidade comercial

---

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Health check |
| POST | `/orcamento` | Calcula o valor sem salvar |
| POST | `/propostas` | Calcula e salva no histórico |
| GET | `/propostas` | Lista todas as propostas salvas |
| GET | `/propostas/{id}` | Busca uma proposta específica |

Documentação interativa disponível em `/docs` com o servidor rodando.

---

## Instalação

```bash
git clone https://github.com/lucascolossal/calculografo-api.git
cd calculografo-api
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload
```

---

## Exemplo de uso

```bash
curl -X POST http://127.0.0.1:8000/orcamento \
  -H "Content-Type: application/json" \
  -d '{
    "horas_captura": 4,
    "horas_edicao": 3,
    "nivel": 6,
    "distancia": "M",
    "urgencia": false,
    "trabalho_chato": false
  }'
```

Resposta:
```json
{
  "valor_sugerido": 361.67
}
```

---

## Stack

- Python 3.14
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

---

## Roadmap

- V1 — motor de cálculo por terminal ([calculografo](https://github.com/lucascolossal/calculografo))
- V2 — API REST com histórico de propostas (atual)
- V3 — precificação por pacotes fixos
- V4 — dados de mercado por localidade

---

## Autor

**Lucas Colossal**  
Técnico em Informática · Fotógrafo freelancer · Estudante de ADS  
[github.com/lucascolossal](https://github.com/lucascolossal)
