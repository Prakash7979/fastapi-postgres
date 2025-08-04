from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database import engine, Base
from .routers import books


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Clean up resources on shutdown
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

# Include routers
app.include_router(books.router, prefix="/api")
