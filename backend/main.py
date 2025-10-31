"""
E-commerce Evolution API - Clean Architecture

FastAPI application con Clean Architecture implementada.
ETAPA 1: Products module refactorizado.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.shared.database import init_db, close_db_connections, check_db_health
from src.products.infrastructure.api.products import router as products_router
from src.users.infrastructure.api.users import router as users_router
from src.orders.infrastructure.api.orders import router as orders_router
from src.shared.api.dashboard import router as dashboard_router


# ============================================================
# LIFECYCLE EVENTS
# ============================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Maneja el ciclo de vida de la aplicación.
    
    Startup:
    - Inicializa la base de datos
    - Crea las tablas si no existen
    
    Shutdown:
    - Cierra las conexiones de la base de datos
    """
    # Startup
    print("🚀 Starting E-commerce Evolution API...")
    print("🔧 Initializing database...")
    await init_db()
    print("✅ Database initialized")
    
    yield
    
    # Shutdown
    print("🛑 Shutting down...")
    await close_db_connections()
    print("✅ Shutdown complete")


# ============================================================
# APPLICATION CONFIGURATION
# ============================================================

app = FastAPI(
    title="E-commerce Evolution API",
    description=(
        "E-commerce API with Clean Architecture\n\n"
        "**ETAPA 3**: Business Logic & State Management\n"
        "- Orders module with Clean Architecture\n"
        "- Cart & Checkout functionality\n"
        "- Stock validation and management\n"
        "- Order status workflow (pending/completed/cancelled)\n"
        "- Users module with JWT authentication\n"
        "- Clean Architecture in Products, Users, and Orders\n"
        "- SQLAlchemy ORM (no SQL injection)\n"
        "- SOLID principles aplicados"
    ),
    version="1.0.0 - Stage 3",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)


# ============================================================
# MIDDLEWARE
# ============================================================

# CORS Configuration
# TODO Etapa 4: Configurar origins específicos y más restrictivo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite y React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# ROUTERS
# ============================================================

# Products router (Clean Architecture)
app.include_router(products_router)

# Users router (Stage 2 - JWT Authentication)
app.include_router(users_router)

# Orders router (Stage 3 - Business Logic)
app.include_router(orders_router)

# Dashboard router (Stage 5 - Admin Panel)
app.include_router(dashboard_router)


# ============================================================
# GENERAL ENDPOINTS
# ============================================================

@app.get("/", tags=["General"])
async def root():
    """
    Root endpoint - API information.
    """
    return {
        "message": "E-commerce Evolution API",
        "version": "1.0.0 - Stage 5",
        "status": "running",
        "documentation": "/docs",
        "stage": {
            "current": 5,
            "name": "Admin Panel & Production Ready",
            "completed": [
                "Products module with Clean Architecture",
                "Users module with JWT authentication",
                "Orders module with business logic",
                "Authentication middleware (JWT verification)",
                "Role-Based Access Control (RBAC)",
                "Dashboard Statistics API",
                "Admin-only endpoints",
                "SQL injection eliminated",
                "SOLID principles applied"
            ],
            "next": "Deploy to Production"
        }
    }


@app.get("/health", tags=["General"])
async def health_check():
    """
    Health check endpoint - Verifies API and database status.
    """
    db_status = await check_db_health()
    
    return {
        "status": "healthy" if db_status["status"] == "healthy" else "degraded",
        "api": "running",
        "database": db_status
    }


# ============================================================
# RUN CONFIGURATION
# ============================================================

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Development mode
        log_level="info"
    )
