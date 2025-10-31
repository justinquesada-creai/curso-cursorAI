"""
Product Repository Interface

Define el contrato para el acceso a datos de productos.
Esta abstracción permite que el dominio no dependa de detalles de implementación.
"""
from abc import ABC, abstractmethod
from typing import List, Optional
from decimal import Decimal
from ..models.product import Product


class IProductRepository(ABC):
    """
    Interface para el repositorio de productos.
    
    Define los métodos que debe implementar cualquier repositorio
    de productos, sin importar la tecnología de persistencia utilizada
    (SQLAlchemy, MongoDB, in-memory, etc.).
    
    Esto permite:
    - Invertir la dependencia (el dominio no depende de la infraestructura)
    - Facilitar testing (crear mocks fácilmente)
    - Cambiar la implementación sin afectar la lógica de negocio
    """
    
    @abstractmethod
    async def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        category: Optional[str] = None,
        min_price: Optional[Decimal] = None,
        max_price: Optional[Decimal] = None,
        search: Optional[str] = None
    ) -> List[Product]:
        """
        Obtiene una lista de productos con filtros opcionales.
        
        Args:
            skip: Número de productos a saltar (para paginación)
            limit: Número máximo de productos a retornar
            category: Filtrar por categoría específica
            min_price: Precio mínimo
            max_price: Precio máximo
            search: Buscar en el nombre del producto
            
        Returns:
            Lista de productos que cumplen con los filtros
        """
        pass
    
    @abstractmethod
    async def get_by_id(self, product_id: int) -> Optional[Product]:
        """
        Obtiene un producto por su ID.
        
        Args:
            product_id: ID del producto a buscar
            
        Returns:
            Producto encontrado o None si no existe
        """
        pass
    
    @abstractmethod
    async def create(self, product: Product) -> Product:
        """
        Crea un nuevo producto en el repositorio.
        
        Args:
            product: Entidad de producto a crear (sin ID)
            
        Returns:
            Producto creado con su ID asignado
        """
        pass
    
    @abstractmethod
    async def update(self, product: Product) -> Product:
        """
        Actualiza un producto existente.
        
        Args:
            product: Entidad de producto con los datos actualizados
            
        Returns:
            Producto actualizado
            
        Raises:
            ValueError: Si el producto no existe
        """
        pass
    
    @abstractmethod
    async def delete(self, product_id: int) -> bool:
        """
        Elimina un producto (soft delete - marca como inactivo).
        
        Args:
            product_id: ID del producto a eliminar
            
        Returns:
            True si se eliminó correctamente, False si no existe
        """
        pass
    
    @abstractmethod
    async def exists(self, product_id: int) -> bool:
        """
        Verifica si un producto existe.
        
        Args:
            product_id: ID del producto a verificar
            
        Returns:
            True si existe, False en caso contrario
        """
        pass



