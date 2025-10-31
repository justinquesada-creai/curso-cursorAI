"""
Get Product By ID Use Case

Caso de uso para obtener un producto específico por su ID.
"""
from typing import Optional
from ..domain.models.product import Product
from ..domain.interfaces.repositories import IProductRepository


class GetProductByIdUseCase:
    """
    Caso de uso: Obtener un producto por su ID.
    
    Responsabilidades:
    - Validar ID de entrada
    - Obtener producto del repositorio
    - Manejar caso de producto no encontrado
    """
    
    def __init__(self, repository: IProductRepository):
        """
        Inicializa el caso de uso con sus dependencias.
        
        Args:
            repository: Implementación del repositorio de productos
        """
        self.repository = repository
    
    async def execute(self, product_id: int) -> Optional[Product]:
        """
        Ejecuta el caso de uso de obtención de producto por ID.
        
        Args:
            product_id: ID del producto a buscar
            
        Returns:
            Producto encontrado o None si no existe
            
        Raises:
            ValueError: Si el ID no es válido
        """
        # Validación de ID
        if product_id <= 0:
            raise ValueError("Product ID must be greater than 0")
        
        # Obtener producto del repositorio
        product = await self.repository.get_by_id(product_id)
        
        return product



