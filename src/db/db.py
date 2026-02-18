import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()
database_url = os.environ.get("postgres_url", "")

if not database_url:
    raise ValueError("Environment variable 'postgres_url' is not set.")

engine = create_engine(database_url)

SessionLocal = sessionmaker(bind=engine)
