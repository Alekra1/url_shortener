from contextlib import asynccontextmanager

from fastapi import FastAPI

from db.db import engine
from db.models import Base, UrlModel


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield
    engine.dispose()


app = FastAPI(lifespan=lifespan)

def get_db():
