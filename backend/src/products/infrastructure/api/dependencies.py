"""
FastAPI Dependencies for Dependency Injection

Proporciona las dependencias necesarias para los endpoints.
FastAPI las inyecta automáticamente usando Depends().
"""
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database import get_db_session
from src.products.application.create_product import CreateProductUseCase
from src.products.application.get_products import GetProductsUseCase
from src.products.application.get_product_by_id import GetProductByIdUseCase
from src.products.application.update_product import UpdateProductUseCase
from src.products.application.delete_product import DeleteProductUseCase
from src.products.executions import ProductsDIContainer


# Repository dependency
async def get_product_repository(
    session: AsyncSession = Depends(get_db_session)
):
    """
    Dependency que proporciona el repositorio de productos.
    
    Args:
        session: Sesión de base de datos inyectada por FastAPI
        
    Returns:
        Instancia del repositorio de productos
    """
    return ProductsDIContainer.get_repository(session)


# Use Case dependencies
async def get_create_product_use_case(
    repository = Depends(get_product_repository)
) -> CreateProductUseCase:
    """Dependency para CreateProductUseCase"""
    return ProductsDIContainer.get_create_product_use_case(repository)


async def get_get_products_use_case(
    repository = Depends(get_product_repository)
) -> GetProductsUseCase:
    """Dependency para GetProductsUseCase"""
    return ProductsDIContainer.get_get_products_use_case(repository)


async def get_get_product_by_id_use_case(
    repository = Depends(get_product_repository)
) -> GetProductByIdUseCase:
    """Dependency para GetProductByIdUseCase"""
    return ProductsDIContainer.get_get_product_by_id_use_case(repository)


async def get_update_product_use_case(
    repository = Depends(get_product_repository)
) -> UpdateProductUseCase:
    """Dependency para UpdateProductUseCase"""
    return ProductsDIContainer.get_update_product_use_case(repository)


async def get_delete_product_use_case(
    repository = Depends(get_product_repository)
) -> DeleteProductUseCase:
    """Dependency para DeleteProductUseCase"""
    return ProductsDIContainer.get_delete_product_use_case(repository)






