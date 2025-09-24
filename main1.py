from pydantic import BaseModel

class QueryRequest(BaseModel):
    host: str
    port: int
    user: str
    password: str
    database: str
    query: str
