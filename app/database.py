from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

# Use environment variable with fallback to local development URL
SQLALCHEMY_DATABASE_URL = "postgresql+asyncpg://username:@localhost/dbname"

engine = create_async_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()


async def get_db():
    async with SessionLocal() as session:
        yield session

 # database.py
# from sqlalchemy import create_engine, Column, Integer, String, Uuid
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker

# SQLALCHEMY_DATABASE_URL = "postgresql://postgres:postgres@localhost/book_db"

# engine = create_engine(SQLALCHEMY_DATABASE_URL)
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base = declarative_base()


# class DBBook(Base):
#     __tablename__ = "books"

#     id = Column(Uuid, primary_key=True, index=True)
#     title = Column(String, nullable=False)
#     author = Column(String(100), nullable=False)
#     description = Column(String(100), nullable=False)
#     rating = Column(Integer, nullable=False)


# Base.metadata.create_all(bind=engine)


# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
