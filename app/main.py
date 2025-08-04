from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database import engine, Base
from .routers.books import router as book_router  # Import your router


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

# Include your router with a prefix (optional)
app.include_router(book_router, prefix="/api/books")
