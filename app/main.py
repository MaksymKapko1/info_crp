from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.db.session import DbSession

app = FastAPI()


@app.get("/health/db")
async def check_db(db: DbSession):
    try:
        result = await db.execute(text("SELECT 1"))
        return {"status": "ok", "db_response": result.scalar()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка БД: {e}")
