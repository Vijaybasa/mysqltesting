from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel

app = FastAPI()

class QueryRequest(BaseModel):
    host: str
    port: int
    user: str
    password: str
    database: str
    query: str

def execute_query(req: QueryRequest, is_select: bool = False):
    try:
        conn = mysql.connector.connect(
            host=req.host,
            port=req.port,
            user=req.user,
            password=req.password,
            database=req.database
        )
        cursor = conn.cursor(dictionary=True)
        cursor.execute(req.query)

        if is_select:
            result = cursor.fetchall()
        else:
            conn.commit()
            result = {"rows_affected": cursor.rowcount}

        cursor.close()
        conn.close()
        return result

    except Exception as e:
        return {"detail": str(e)}

@app.post("/fetch")
def fetch_data(request: QueryRequest):
    return execute_query(request, is_select=True)

@app.post("/insert")
def insert_data(request: QueryRequest):
    return execute_query(request)

@app.post("/update")
def update_data(request: QueryRequest):
    return execute_query(request)

@app.post("/delete")
def delete_data(request: QueryRequest):
    return execute_query(request)
