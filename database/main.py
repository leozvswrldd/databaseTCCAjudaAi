from fastapi import FastAPI
import mysql.connector

app = FastAPI()

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="SUA_SENHA",
        database="fiverr_db"
    )

@app.get("/")
def raiz():
    return {"mensagem": "API do Projeto Freelance ativa!"}


@app.get("/servicos/{preco_max}")
def buscar_por_preco(preco_max: float):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    
    query = "SELECT title, price, stars FROM gigs WHERE price <= %s ORDER BY price DESC LIMIT 10"
    cursor.execute(query, (preco_max,))
    
    resultados = cursor.fetchall()
    cursor.close()
    conn.close()
    return {"filtros": f"Serviços até ${preco_max}", "dados": resultados}