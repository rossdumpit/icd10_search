from fastapi import FastAPI
from fastapi.responses import FileResponse
from py_to_pos import cursor
import re

app = FastAPI()

@app.get("/")
def serve_frontend():
    return FileResponse("front.html")



@app.get("/search")
def search(table: str, query: str):

    if re.match(r'^[A-Z][0-9]', query):
        sql = f"""SELECT * FROM {table} WHERE code LIKE %s"""
        params = (query + '%',)
    elif len(query) < 5:
        sql = f"SELECT * FROM {table} WHERE description ILIKE %s"
        params = ('%' + query + '%',)
    else:
        sql = f"""
        SELECT *, 
            similarity(description, %s) AS score 
        FROM {table} 
        WHERE description %% %s
        ORDER BY score DESC
        """
        params = (query, query)


    cursor.execute("SET pg_trgm.similarity_threshold = 0.1")
    cursor.execute(sql, params)
    results = cursor.fetchall()

    if results:
        return [{"code": r[0], "heading": r[1], "description": r[2]} for r in results]
    else:
        return "not found"
