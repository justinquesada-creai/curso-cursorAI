"""
Order Domain Entity

Entidad de dominio para Order (Orden de compra).
Contiene las reglas de negocio y validaciones.
"""
from dataclasses import dataclass, field
from decimal import Decimal
from datetime import datetime
from typing import Optional, List
from enum import Enum


class OrderStatus(str, Enum):
    """
    Estados posibles de una orden.
    
    Workflow:
    PENDING → COMPLETED o CANCELLED
    """
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


@dataclass
class Order:
    """
    Entidad Order - Representa una orden de compra.
    
    Reglas de negocio:
    - El total debe ser mayor a 0
    - Una orden debe tener al menos 1 item
    - El status debe seguir el workflow válido
    - Una vez completada/cancelada, no se puede cambiar
    """
    id: Optional[int]
    user_id: int
    total: Decimal
    status: OrderStatus = OrderStatus.PENDING
    items: List['OrderItem'] = field(default_factory=list)
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validaciones de negocio al crear la orden"""
        # Validar total
        if self.total <= 0:
            raise ValueError("Order total must be greater than 0")
        
        # Validar que el status sea válido
        if isinstance(self.status, str):
            try:
                self.status = OrderStatus(self.status)
            except ValueError:
                raise ValueError(f"Invalid order status: {self.status}")
    
    def can_update_status(self, new_status: OrderStatus) -> bool:
        """
        Verifica si se puede cambiar al nuevo status.
        
        Reglas:
        - Pending → Completed: ✅ Permitido
        - Pending → Cancelled: ✅ Permitido
        - Completed → Cualquier otro: ❌ No permitido
        - Cancelled → Cualquier otro: ❌ No permitido
        """
        # Si ya está completada o cancelada, no se puede cambiar
        if self.status in [OrderStatus.COMPLETED, OrderStatus.CANCELLED]:
            return False
        
        # Si está pending, solo puede ir a completed o cancelled
        if self.status == OrderStatus.PENDING:
            return new_status in [OrderStatus.COMPLETED, OrderStatus.CANCELLED]
        
        return False
    
    def update_status(self, new_status: OrderStatus) -> None:
        """
        Actualiza el status de la orden si es válido.
        
        Raises:
            ValueError: Si el cambio de status no es permitido
        """
        if not self.can_update_status(new_status):
            raise ValueError(
                f"Cannot change order status from {self.status} to {new_status}"
            )
        
        self.status = new_status
    
    def calculate_total(self) -> Decimal:
        """
        Calcula el total de la orden basado en sus items.
        
        Returns:
            Decimal: Suma de (price * quantity) de todos los items
        """
        return sum(
            (item.price * item.quantity for item in self.items),
            Decimal("0")
        )
    
    def add_item(self, item: 'OrderItem') -> None:
        """
        Agrega un item a la orden.
        
        Args:
            item: OrderItem a agregar
        """
        self.items.append(item)
        # Recalcular total si es necesario
        # (en la práctica, el total viene calculado del frontend)
    
    def is_pending(self) -> bool:
        """Verifica si la orden está pendiente"""
        return self.status == OrderStatus.PENDING
    
    def is_completed(self) -> bool:
        """Verifica si la orden está completada"""
        return self.status == OrderStatus.COMPLETED
    
    def is_cancelled(self) -> bool:
        """Verifica si la orden está cancelada"""
        return self.status == OrderStatus.CANCELLED


# Para evitar problemas de importación circular
from .order_item import OrderItem
Order.__annotations__['items'] = List[OrderItem]

