from __future__ import annotations

from sqlalchemy import text
from database import engine,init_db

def run_sql(query:str)->str:
    """"Executes a raw SQL query and returns the result as a string."""

    with engine.begin() as conn:
        result=conn.execute(text(query))
        return result.fetchall() if result.returns_rows else result.rowcount

query="""SELECT * FROM appointments"""
print(run_sql(query))