from fastapi import FastAPI

from .database import Base, engine
from .routers import notes as notes_router
from .auth import routes as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router.router)
app.include_router(notes_router.router)

@app.get("/")
def root():
    return {"message": "Notes API running"}
