from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database import engine, Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        # Create tables on startup
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        yield
    finally:
        # Clean up resources on shutdown
        await engine.dispose()

app = FastAPI(lifespan=lifespan)
