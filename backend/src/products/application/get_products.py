"""
Get Products Use Case

Caso de uso para obtener lista de productos con filtros opcionales.
"""
from typing import List, Optional
from decimal import Decimal
from ..domain.models.product import Product
from ..domain.interfaces.repositories import IProductRepository


class GetProductsUseCase:
    """
    Caso de uso: Obtener lista de productos con filtros.
    
    Responsabilidades:
    - Validar parámetros de entrada
    - Aplicar lógica de filtrado
    - Obtener productos del repositorio
    """
    
    def __init__(self, repository: IProductRepository):
        """
        Inicializa el caso de uso con sus dependencias.
        
        Args:
            repository: Implementación del repositorio de productos
        """
        self.repository = repository
    
    async def execute(
        self,
        skip: int = 0,
        limit: int = 100,
        category: Optional[str] = None,
        min_price: Optional[Decimal] = None,
        max_price: Optional[Decimal] = None,
        search: Optional[str] = None
    ) -> List[Product]:
        """
        Ejecuta el caso de uso de obtención de productos.
        
        Args:
            skip: Número de productos a saltar (paginación)
            limit: Número máximo de productos a retornar
            category: Filtrar por categoría
            min_price: Precio mínimo
            max_price: Precio máximo
            search: Buscar en nombre del producto
            
        Returns:
            Lista de productos que cumplen con los filtros
            
        Raises:
            ValueError: Si los parámetros no son válidos
        """
        # Validaciones de parámetros
        if skip < 0:
            skip = 0
        
        if limit <= 0 or limit > 100:
            limit = 100
        
        if min_price is not None and min_price < 0:
            raise ValueError("min_price must be >= 0")
        
        if max_price is not None and max_price < 0:
            raise ValueError("max_price must be >= 0")
        
        if min_price is not None and max_price is not None and min_price > max_price:
            raise ValueError("min_price cannot be greater than max_price")
        
        # Limpiar búsqueda si está presente
        if search is not None:
            search = search.strip()
            if not search:
                search = None
        
        # Limpiar categoría si está presente
        if category is not None:
            category = category.strip()
            if not category:
                category = None
        
        # Obtener productos usando el repositorio
        products = await self.repository.get_all(
            skip=skip,
            limit=limit,
            category=category,
            min_price=min_price,
            max_price=max_price,
            search=search
        )
        
        return products



