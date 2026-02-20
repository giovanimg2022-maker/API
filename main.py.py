from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from supabase import create_client, Client
import os

app = FastAPI()

# Configurações do Supabase (serão configuradas no painel do Render)
SUPABASE_URL = os.environ.get("https://ccgtdthlcttunguulzoo.supabase.co")
SUPABASE_KEY = os.environ.get("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNjZ3RkdGhsY3R0dW5ndXVsem9vIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjI1Mjg5ODksImV4cCI6MjA3ODEwNDk4OX0.JduWRjjmR0X1DnUH6MSgTZ0j5zRaQrMJcJyRkqcU5as")
API_SECRET_TOKEN = "K@rol4310" # Uma senha entre seu App e a API

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Modelo de dados que a API espera receber do VB.NET
class LeituraImpressora(BaseModel):
    serial: str
    total: int
    cliente: str

@app.get("/")
def home():
    return {"status": "API Online"}

@app.post("/registrar")
async def registrar_leitura(dados: LeituraImpressora, x_auth_token: str = Header(None)):
    # Validação simples de segurança
    if x_auth_token != API_SECRET_TOKEN:
        raise HTTPException(status_code=401, detail="Não autorizado")

    try:
        # Insere os dados na tabela do Supabase
        resposta = supabase.table("external_meter_collections").insert({
            "serial_number": dados.serial,
            "bw_count": dados.total,
            "cliente_id": dados.cliente
        }).execute()
        
        return {"message": "Sincronizado com sucesso!", "data": resposta.data}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))