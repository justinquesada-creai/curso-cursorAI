"""
Update Order Status Use Case

Caso de uso para actualizar el estado de una orden (admin only).
"""
from src.orders.domain.models.order import Order, OrderStatus
from src.orders.domain.interfaces.repositories import IOrderRepository


class UpdateOrderStatusUseCase:
    """
    Caso de uso: Actualizar status de una orden.
    
    Responsabilidades:
    - Validar que la orden exista
    - Validar que el cambio de status sea permitido
    - Actualizar el status
    
    ⚠️ Este caso de uso debe ser usado solo por administradores.
    La autorización se maneja en la capa de API.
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
        order_id: int,
        new_status: OrderStatus
    ) -> Order:
        """
        Actualiza el status de una orden.
        
        Args:
            order_id: ID de la orden
            new_status: Nuevo status
            
        Returns:
            Orden actualizada
            
        Raises:
            ValueError: Si la orden no existe o el cambio no es válido
        """
        # 1. Verificar que la orden exista
        order = await self.repository.get_by_id(order_id)
        if not order:
            raise ValueError(f"Order {order_id} not found")
        
        # 2. Validar cambio de status (usa lógica del dominio)
        if not order.can_update_status(new_status):
            raise ValueError(
                f"Cannot change order status from {order.status} to {new_status}"
            )
        
        # 3. Actualizar status
        updated_order = await self.repository.update_status(order_id, new_status)
        
        return updated_order

