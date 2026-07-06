from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from app.core.config import settings

# 1. Create the async engine. 
# pool_pre_ping checks if the connection is alive before using it.
engine = create_async_engine(
    settings.async_database_uri,
    echo=False, # Set to True to see raw SQL in the terminal for debugging
    future=True,
    pool_pre_ping=True
)

# 2. Create a session factory. 
# We use this to generate a new database session for every API request.
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

# 3. Create the Base class. All our models (tables) will inherit from this.
Base = declarative_base()

# 4. Dependency Injection function.
# This yields a session to the API route, and ensures it closes when the route finishes.
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session