from fastapi import FastAPI

from app.routers.create_wallet import router

app = FastAPI()


app.include_router(router)
