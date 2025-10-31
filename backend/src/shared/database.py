"""
Shared Database Configuration with SQLAlchemy Async

Configuración centralizada de base de datos usando SQLAlchemy async.
Proporciona session management, engine configuration y base declarativa.
"""
import os
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncEngine,
    create_async_engine,
    async_sessionmaker
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.pool import NullPool, StaticPool


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

# Database URL (SQLite async con aiosqlite)
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite+aiosqlite:///./ecommerce.db"
)

# Determinar si estamos en testing
IS_TESTING = os.getenv("TESTING", "false").lower() == "true"

# ============================================================
# SQLALCHEMY BASE
# ============================================================

# Base declarativa para todos los modelos ORM
Base = declarative_base()


# ============================================================
# ENGINE CONFIGURATION
# ============================================================

def create_engine() -> AsyncEngine:
    """
    Crea y configura el motor de base de datos async.
    
    Configuraciones:
    - echo=False: No imprimir SQL queries (cambiar a True para debug)
    - future=True: Usar SQLAlchemy 2.0 style
    - poolclass: StaticPool para SQLite, NullPool para testing
    
    Returns:
        AsyncEngine configurado
    """
    connect_args = {}
    poolclass = None
    
    if "sqlite" in DATABASE_URL:
        # Configuración específica para SQLite
        connect_args = {"check_same_thread": False}
        
        if IS_TESTING:
            # En testing: usar in-memory database con StaticPool
            poolclass = StaticPool
        else:
            # En producción con SQLite: sin pooling
            poolclass = NullPool
    
    engine = create_async_engine(
        DATABASE_URL,
        echo=False,  # Set to True for SQL query logging
        future=True,  # SQLAlchemy 2.0 style
        connect_args=connect_args,
        poolclass=poolclass
    )
    
    return engine


# Motor global (se inicializa al importar el módulo)
engine: AsyncEngine = create_engine()


# ============================================================
# SESSION CONFIGURATION
# ============================================================

# Session maker configurado
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,  # No expire objects after commit
    autocommit=False,
    autoflush=False
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency para obtener una sesión de base de datos.
    
    Se usa con FastAPI Depends() para inyectar sesiones en endpoints.
    La sesión se cierra automáticamente al finalizar la request.
    
    Yields:
        AsyncSession: Sesión de SQLAlchemy
        
    Example:
        ```python
        @router.get("/products")
        async def get_products(
            session: AsyncSession = Depends(get_db_session)
        ):
            # usar session aquí
        ```
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

async def init_db():
    """
    Inicializa la base de datos creando todas las tablas.
    
    En un proyecto real, esto debería hacerse con migraciones (Alembic).
    Para el proyecto educativo, creamos las tablas directamente.
    """
    async with engine.begin() as conn:
        # Importar todos los modelos para que Base los conozca
        from src.products.infrastructure.db.models import ProductModel
        from src.users.infrastructure.db.models import UserModel
        from src.orders.infrastructure.db.models import OrderModel, OrderItemModel
        
        # Crear todas las tablas
        await conn.run_sync(Base.metadata.create_all)
        
        print("✅ Database tables created successfully")


async def drop_db():
    """
    Elimina todas las tablas de la base de datos.
    
    ⚠️ PELIGROSO: Solo usar en desarrollo/testing.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        print("⚠️  All database tables dropped")


async def reset_db():
    """
    Resetea la base de datos (drop + create).
    
    ⚠️ PELIGROSO: Solo usar en desarrollo/testing.
    """
    await drop_db()
    await init_db()
    print("✅ Database reset completed")


# ============================================================
# DATABASE HEALTH CHECK
# ============================================================

async def check_db_health() -> dict:
    """
    Verifica el estado de salud de la base de datos.
    
    Returns:
        Dict con información del estado de la BD
    """
    try:
        async with AsyncSessionLocal() as session:
            # Test simple query
            result = await session.execute("SELECT 1")
            result.scalar()
            
            return {
                "status": "healthy",
                "database_url": DATABASE_URL.split("://")[0],  # Solo el tipo
                "connection_test": "passed"
            }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "database_url": DATABASE_URL.split("://")[0]
        }


# ============================================================
# CONTEXT MANAGERS
# ============================================================

class DatabaseSession:
    """
    Context manager para sesiones de base de datos.
    
    Útil para usar fuera de FastAPI (scripts, tests, etc.).
    
    Example:
        ```python
        async with DatabaseSession() as session:
            # usar session aquí
        ```
    """
    
    def __init__(self):
        self.session: AsyncSession = None
    
    async def __aenter__(self) -> AsyncSession:
        self.session = AsyncSessionLocal()
        return self.session
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            await self.session.rollback()
        else:
            await self.session.commit()
        
        await self.session.close()


# ============================================================
# LIFECYCLE EVENTS
# ============================================================

async def close_db_connections():
    """
    Cierra todas las conexiones de la base de datos.
    
    Debe llamarse al shutdown de la aplicación.
    """
    await engine.dispose()
    print("✅ Database connections closed")
