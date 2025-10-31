"""
FastAPI Dependencies for Orders Module

Proporciona las dependencias necesarias para los endpoints de órdenes.
"""
from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database import get_db_session
from src.orders.application.create_order import CreateOrderUseCase
from src.orders.application.get_user_orders import GetUserOrdersUseCase
from src.orders.application.get_order_by_id import GetOrderByIdUseCase
from src.orders.application.update_order_status import UpdateOrderStatusUseCase
from src.orders.executions import OrdersDIContainer
from src.products.executions import ProductsDIContainer


# ============================================
# REPOSITORY DEPENDENCIES
# ============================================

async def get_order_repository(
    session: AsyncSession = Depends(get_db_session)
):
    """
    Dependency que proporciona el repositorio de órdenes.
    
    Args:
        session: Sesión de base de datos inyectada por FastAPI
        
    Returns:
        Instancia del repositorio de órdenes
    """
    return OrdersDIContainer.get_repository(session)


async def get_product_repository(
    session: AsyncSession = Depends(get_db_session)
):
    """
    Dependency que proporciona el repositorio de productos.
    
    Necesario para validar stock en CreateOrderUseCase.
    """
    return ProductsDIContainer.get_repository(session)


# ============================================
# USE CASE DEPENDENCIES
# ============================================

async def get_create_order_use_case(
    order_repository=Depends(get_order_repository),
    product_repository=Depends(get_product_repository)
) -> CreateOrderUseCase:
    """Dependency para CreateOrderUseCase"""
    return OrdersDIContainer.get_create_order_use_case(
        order_repository,
        product_repository
    )


async def get_get_user_orders_use_case(
    repository=Depends(get_order_repository)
) -> GetUserOrdersUseCase:
    """Dependency para GetUserOrdersUseCase"""
    return OrdersDIContainer.get_get_user_orders_use_case(repository)


async def get_get_order_by_id_use_case(
    repository=Depends(get_order_repository)
) -> GetOrderByIdUseCase:
    """Dependency para GetOrderByIdUseCase"""
    return OrdersDIContainer.get_get_order_by_id_use_case(repository)


async def get_update_order_status_use_case(
    repository=Depends(get_order_repository)
) -> UpdateOrderStatusUseCase:
    """Dependency para UpdateOrderStatusUseCase"""
    return OrdersDIContainer.get_update_order_status_use_case(repository)


# ============================================
# AUTH DEPENDENCIES (Stage 4 - REAL AUTH)
# ============================================

# Importar auth dependencies desde shared middleware
from src.shared.middleware.auth import get_current_user, require_admin

