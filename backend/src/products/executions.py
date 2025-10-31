"""
Products Dependency Injection Container

Centraliza la creación y configuración de todas las dependencias del módulo products.
Facilita el testing y permite cambiar implementaciones fácilmente.
"""
from sqlalchemy.ext.asyncio import AsyncSession

from .domain.interfaces.repositories import IProductRepository
from .infrastructure.db.repositories.product_repository import ProductRepository
from .application.create_product import CreateProductUseCase
from .application.get_products import GetProductsUseCase
from .application.get_product_by_id import GetProductByIdUseCase
from .application.update_product import UpdateProductUseCase
from .application.delete_product import DeleteProductUseCase


class ProductsDIContainer:
    """
    Contenedor de Dependency Injection para el módulo Products.
    
    Proporciona factory methods para crear instancias de:
    - Repositories
    - Use Cases
    
    Beneficios:
    - Single Source of Truth para dependencias
    - Facilita testing (reemplazar implementaciones)
    - Hace explícitas las dependencias
    """
    
    # ============================================================
    # REPOSITORY FACTORIES
    # ============================================================
    
    @staticmethod
    def get_repository(session: AsyncSession) -> IProductRepository:
        """
        Factory para crear el repositorio de productos.
        
        Args:
            session: Sesión async de SQLAlchemy
            
        Returns:
            Implementación del repositorio (ProductRepository)
        """
        return ProductRepository(session)
    
    # ============================================================
    # USE CASE FACTORIES
    # ============================================================
    
    @staticmethod
    def get_create_product_use_case(
        repository: IProductRepository
    ) -> CreateProductUseCase:
        """
        Factory para CreateProductUseCase.
        
        Args:
            repository: Repositorio de productos
            
        Returns:
            Instancia de CreateProductUseCase
        """
        return CreateProductUseCase(repository)
    
    @staticmethod
    def get_get_products_use_case(
        repository: IProductRepository
    ) -> GetProductsUseCase:
        """
        Factory para GetProductsUseCase.
        
        Args:
            repository: Repositorio de productos
            
        Returns:
            Instancia de GetProductsUseCase
        """
        return GetProductsUseCase(repository)
    
    @staticmethod
    def get_get_product_by_id_use_case(
        repository: IProductRepository
    ) -> GetProductByIdUseCase:
        """
        Factory para GetProductByIdUseCase.
        
        Args:
            repository: Repositorio de productos
            
        Returns:
            Instancia de GetProductByIdUseCase
        """
        return GetProductByIdUseCase(repository)
    
    @staticmethod
    def get_update_product_use_case(
        repository: IProductRepository
    ) -> UpdateProductUseCase:
        """
        Factory para UpdateProductUseCase.
        
        Args:
            repository: Repositorio de productos
            
        Returns:
            Instancia de UpdateProductUseCase
        """
        return UpdateProductUseCase(repository)
    
    @staticmethod
    def get_delete_product_use_case(
        repository: IProductRepository
    ) -> DeleteProductUseCase:
        """
        Factory para DeleteProductUseCase.
        
        Args:
            repository: Repositorio de productos
            
        Returns:
            Instancia de DeleteProductUseCase
        """
        return DeleteProductUseCase(repository)






