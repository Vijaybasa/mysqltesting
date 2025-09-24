# 

from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection, fetch_records, insert_record, update_record, delete_record

app = FastAPI()


# ------------------ MODELS ------------------
class MYSQLConnection(BaseModel):
    host: str
    port: int
    user: str
    password: str
    database: str


class MyFetchRecords(MYSQLConnection):
    query: str


class MyInsertRecord(MYSQLConnection):
    query: str


class MyUpdateRecord(MYSQLConnection): 
    query: str


class MyDeleteRecord(MYSQLConnection):  
    query: str


@app.post("/test_connection")
def test_mysql(conn: MYSQLConnection):
    return get_connection(
        host=conn.host,
        port=conn.port,
        user=conn.user,
        password=conn.password,
        database=conn.database
    )


@app.post("/fetch_records")
def run_query(conn: MyFetchRecords):
    return fetch_records(
        host=conn.host,
        port=conn.port,
        user=conn.user,
        password=conn.password,
        database=conn.database,
        query=conn.query
    )


@app.post("/insert_record")
def insert_mysql_record(conn: MyInsertRecord):
    return insert_record(
        host=conn.host,
        port=conn.port,
        user=conn.user,
        password=conn.password,
        database=conn.database,
        query=conn.query
    )


@app.put("/update_record")
def update_mysql_record(conn: MyUpdateRecord):
    return update_record(
        host=conn.host,
        port=conn.port,
        user=conn.user,
        password=conn.password,
        database=conn.database,
        query=conn.query
    )



@app.delete("/delete_record")
def delete_mysql_record(conn: MyDeleteRecord):
    return delete_record(
        host=conn.host,
        port=conn.port,
        user=conn.user,
        password=conn.password,
        database=conn.database,
        query=conn.query
    )
