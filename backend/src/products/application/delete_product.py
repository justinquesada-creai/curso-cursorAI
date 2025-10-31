"""
Delete Product Use Case

Caso de uso para eliminar un producto (soft delete).
"""
from ..domain.interfaces.repositories import IProductRepository


class DeleteProductUseCase:
    """
    Caso de uso: Eliminar un producto (soft delete).
    
    Responsabilidades:
    - Validar que el producto existe
    - Realizar soft delete (marcar como inactivo)
    - No eliminar físicamente el registro
    """
    
    def __init__(self, repository: IProductRepository):
        """
        Inicializa el caso de uso con sus dependencias.
        
        Args:
            repository: Implementación del repositorio de productos
        """
        self.repository = repository
    
    async def execute(self, product_id: int) -> bool:
        """
        Ejecuta el caso de uso de eliminación de producto.
        
        Implementa soft delete: el producto se marca como inactivo
        pero no se elimina físicamente de la base de datos.
        
        Args:
            product_id: ID del producto a eliminar
            
        Returns:
            True si se eliminó correctamente, False si no existe
            
        Raises:
            ValueError: Si el ID no es válido
        """
        # Validar ID
        if product_id <= 0:
            raise ValueError("Product ID must be greater than 0")
        
        # Ejecutar soft delete en el repositorio
        deleted = await self.repository.delete(product_id)
        
        return deleted



