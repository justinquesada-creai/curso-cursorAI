"""
Get Order By ID Use Case

Caso de uso para obtener una orden específica por su ID.
"""
from typing import Optional

from src.orders.domain.models.order import Order
from src.orders.domain.interfaces.repositories import IOrderRepository


class GetOrderByIdUseCase:
    """
    Caso de uso: Obtener una orden por ID.
    
    Responsabilidades:
    - Obtener orden con sus items
    - Retornar None si no existe
    """
    
    def __init__(self, repository: IOrderRepository):
        """
        Inicializa el caso de uso.
        
        Args:
            repository: Repositorio de órdenes
        """
        self.repository = repository
    
    async def execute(self, order_id: int) -> Optional[Order]:
        """
        Obtiene una orden por su ID.
        
        Args:
            order_id: ID de la orden
            
        Returns:
            Orden encontrada o None
        """
        order = await self.repository.get_by_id(order_id)
        return order

