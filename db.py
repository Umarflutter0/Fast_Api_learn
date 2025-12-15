# from sqlalchemy.orm import sessionmaker
# from sqlalchemy import create_engine


# DATABASE_URL = "postgresql+psycopg2://postgres:123456@localhost:5432/fastapi_db"
# engine=create_engine(DATABASE_URL)
# SessionLocal =sessionmaker(autoflush=False, autocommit=False,bind=engine)

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    raise ValueError("DATABASE_URL environment variable not set")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
