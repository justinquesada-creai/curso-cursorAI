"""
Pydantic Schemas for Orders API

Schemas para validación de requests y responses de órdenes.
"""
from decimal import Decimal
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator

from src.orders.domain.models.order import OrderStatus


# ============================================
# ORDER ITEM SCHEMAS
# ============================================

class OrderItemCreateSchema(BaseModel):
    """
    Schema para crear un item en la orden.
    
    Usado en el request de crear orden.
    """
    product_id: int = Field(..., description="ID del producto", gt=0)
    quantity: int = Field(..., description="Cantidad a ordenar", gt=0, le=100)


class OrderItemResponseSchema(BaseModel):
    """
    Schema para respuesta de un item de orden.
    """
    id: int
    product_id: int
    product_name: str
    quantity: int
    price: Decimal
    subtotal: Decimal
    
    class Config:
        from_attributes = True


# ============================================
# ORDER SCHEMAS
# ============================================

class OrderCreateSchema(BaseModel):
    """
    Schema para crear una orden.
    
    El usuario envía lista de items (product_id + quantity).
    El backend calcula el total.
    """
    items: List[OrderItemCreateSchema] = Field(
        ...,
        description="Items de la orden",
        min_length=1,
        max_length=50
    )
    
    @field_validator('items')
    @classmethod
    def validate_items(cls, v: List[OrderItemCreateSchema]) -> List[OrderItemCreateSchema]:
        """Validar que haya al menos un item"""
        if not v or len(v) == 0:
            raise ValueError("Order must have at least one item")
        return v


class OrderResponseSchema(BaseModel):
    """
    Schema para respuesta de una orden.
    """
    id: int
    user_id: int
    total: Decimal
    status: OrderStatus
    items: List[OrderItemResponseSchema]
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class OrderListResponseSchema(BaseModel):
    """
    Schema para respuesta de lista de órdenes.
    """
    orders: List[OrderResponseSchema]
    total: int
    skip: int
    limit: int


class OrderStatusUpdateSchema(BaseModel):
    """
    Schema para actualizar el status de una orden (admin only).
    """
    status: OrderStatus = Field(..., description="Nuevo status de la orden")


class MessageResponseSchema(BaseModel):
    """
    Schema genérico para respuestas con mensaje.
    """
    message: str


# ============================================
# HELPER FUNCTIONS
# ============================================

def order_to_response(order) -> OrderResponseSchema:
    """
    Convierte una entidad Order a OrderResponseSchema.
    
    Args:
        order: Entidad Order del dominio
        
    Returns:
        OrderResponseSchema para la API
    """
    return OrderResponseSchema(
        id=order.id,
        user_id=order.user_id,
        total=order.total,
        status=order.status,
        items=[
            OrderItemResponseSchema(
                id=item.id,
                product_id=item.product_id,
                product_name=item.product_name,
                quantity=item.quantity,
                price=item.price,
                subtotal=item.get_subtotal()
            )
            for item in order.items
        ],
        created_at=order.created_at,
        updated_at=order.updated_at
    )

