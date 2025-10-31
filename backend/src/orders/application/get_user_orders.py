"""
Get User Orders Use Case

Caso de uso para obtener las órdenes de un usuario.
"""
from typing import List

from src.orders.domain.models.order import Order
from src.orders.domain.interfaces.repositories import IOrderRepository


class GetUserOrdersUseCase:
    """
    Caso de uso: Obtener órdenes de un usuario.
    
    Responsabilidades:
    - Obtener lista de órdenes del usuario
    - Ordenar por fecha (más recientes primero)
    - Soportar paginación
    """
    
    def __init__(self, repository: IOrderRepository):
        """
        Inicializa el caso de uso.
        
        Args:
            repository: Repositorio de órdenes
        """
        self.repository = repository
    
    async def execute(
        self,
        user_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> List[Order]:
        """
        Obtiene las órdenes de un usuario.
        
        Args:
            user_id: ID del usuario
            skip: Cantidad a saltar (paginación)
            limit: Límite de resultados
            
        Returns:
            Lista de órdenes del usuario
        """
        # Validar parámetros
        if skip < 0:
            skip = 0
        if limit <= 0 or limit > 100:
            limit = 100
        
        # Obtener órdenes
        orders = await self.repository.get_by_user(
            user_id=user_id,
            skip=skip,
            limit=limit
        )
        
        return orders

