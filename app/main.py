from fastapi import FastAPI

from . import models
from .database import Base, engine
from .routers import auth, profile

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(profile.router)


@app.get("/")
def root():
    return {"message": "Hello FastAPI"}
