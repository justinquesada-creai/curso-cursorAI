"""
FastAPI Endpoints for Orders

Thin controllers: solo manejan HTTP requests/responses.
Toda la lógica de negocio está en los Use Cases.
"""
from typing import List
from fastapi import APIRouter, HTTPException, Depends, Query, status

from src.orders.application.create_order import CreateOrderUseCase, CreateOrderInput
from src.orders.application.get_user_orders import GetUserOrdersUseCase
from src.orders.application.get_order_by_id import GetOrderByIdUseCase
from src.orders.application.update_order_status import UpdateOrderStatusUseCase
from src.orders.domain.models.order import OrderStatus

from .schemas import (
    OrderCreateSchema,
    OrderResponseSchema,
    OrderListResponseSchema,
    OrderStatusUpdateSchema,
    MessageResponseSchema,
    order_to_response
)
from .dependencies import (
    get_create_order_use_case,
    get_get_user_orders_use_case,
    get_get_order_by_id_use_case,
    get_update_order_status_use_case,
)
from src.shared.middleware.auth import get_current_user, require_admin
from src.users.domain.models.user import User


# ============================================
# ROUTER CONFIGURATION
# ============================================

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


# ============================================
# ENDPOINTS
# ============================================

@router.post(
    "/",
    response_model=OrderResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new order",
    description=(
        "Creates a new order with the specified items.\n\n"
        "**Business Logic:**\n"
        "- Validates that all products exist\n"
        "- Validates sufficient stock\n"
        "- Calculates total based on current product prices\n"
        "- Updates product stock\n"
        "- Creates order with PENDING status\n\n"
        "**Authentication:** Required (TODO Stage 4)\n"
        "**Authorization:** Customer or Admin"
    )
)
async def create_order(
    order_data: OrderCreateSchema,
    current_user: User = Depends(get_current_user),
    use_case: CreateOrderUseCase = Depends(get_create_order_use_case)
):
    """
    Crea una nueva orden.
    
    Args:
        order_data: Datos de la orden (items)
        user_id: ID del usuario autenticado (desde JWT)
        use_case: Caso de uso inyectado
        
    Returns:
        Orden creada con sus items
        
    Raises:
        400 Bad Request: Si hay errores de validación o stock insuficiente
        500 Internal Server Error: Si hay errores inesperados
    """
    try:
        # Preparar input para el use case
        input_data = CreateOrderInput(
            user_id=current_user.id,
            items=[
                {"product_id": item.product_id, "quantity": item.quantity}
                for item in order_data.items
            ]
        )
        
        # Ejecutar caso de uso
        order = await use_case.execute(input_data)
        
        # Mapear a schema de respuesta
        return order_to_response(order)
        
    except ValueError as e:
        # Errores de validación de negocio
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        # Otros errores
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating order: {str(e)}"
        )


@router.get(
    "/",
    response_model=OrderListResponseSchema,
    summary="Get user orders",
    description=(
        "Gets all orders for the authenticated user.\n\n"
        "Orders are returned in descending order (most recent first).\n\n"
        "**Authentication:** Required (TODO Stage 4)\n"
        "**Authorization:** Customer or Admin"
    )
)
async def get_my_orders(
    skip: int = Query(0, ge=0, description="Number of orders to skip"),
    limit: int = Query(20, ge=1, le=100, description="Max number of orders to return"),
    current_user: User = Depends(get_current_user),
    use_case: GetUserOrdersUseCase = Depends(get_get_user_orders_use_case)
):
    """
    Obtiene las órdenes del usuario autenticado.
    
    Args:
        skip: Cantidad de órdenes a saltar (paginación)
        limit: Límite de órdenes a retornar
        user_id: ID del usuario autenticado
        use_case: Caso de uso inyectado
        
    Returns:
        Lista de órdenes del usuario
    """
    try:
        # Ejecutar caso de uso
        orders = await use_case.execute(
            user_id=current_user.id,
            skip=skip,
            limit=limit
        )
        
        # Mapear a schema de respuesta
        return OrderListResponseSchema(
            orders=[order_to_response(order) for order in orders],
            total=len(orders),
            skip=skip,
            limit=limit
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting orders: {str(e)}"
        )


@router.get(
    "/{order_id}",
    response_model=OrderResponseSchema,
    summary="Get order by ID",
    description=(
        "Gets a specific order by its ID.\n\n"
        "**Authentication:** Required (TODO Stage 4)\n"
        "**Authorization:** Owner or Admin"
    )
)
async def get_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    use_case: GetOrderByIdUseCase = Depends(get_get_order_by_id_use_case)
):
    """
    Obtiene una orden específica por ID.
    
    Args:
        order_id: ID de la orden
        user_id: ID del usuario autenticado
        use_case: Caso de uso inyectado
        
    Returns:
        Orden encontrada
        
    Raises:
        404 Not Found: Si la orden no existe
        403 Forbidden: Si el usuario no es dueño de la orden (TODO Stage 4)
    """
    try:
        # Obtener orden
        order = await use_case.execute(order_id)
        
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order {order_id} not found"
            )
        
        # TODO Stage 4: Verificar que el usuario sea dueño de la orden o admin
        # if order.user_id != user_id and not is_admin(user):
        #     raise HTTPException(status_code=403, detail="Access denied")
        
        return order_to_response(order)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting order: {str(e)}"
        )


@router.patch(
    "/{order_id}/status",
    response_model=OrderResponseSchema,
    summary="Update order status (Admin only)",
    description=(
        "Updates the status of an order.\n\n"
        "**Status Workflow:**\n"
        "- PENDING → COMPLETED ✅\n"
        "- PENDING → CANCELLED ✅\n"
        "- COMPLETED → (any) ❌ Cannot change\n"
        "- CANCELLED → (any) ❌ Cannot change\n\n"
        "**Authentication:** Required (TODO Stage 4)\n"
        "**Authorization:** Admin only"
    )
)
async def update_order_status(
    order_id: int,
    status_data: OrderStatusUpdateSchema,
    admin_user: User = Depends(require_admin),
    use_case: UpdateOrderStatusUseCase = Depends(get_update_order_status_use_case)
):
    """
    Actualiza el status de una orden (solo admin).
    
    Args:
        order_id: ID de la orden
        status_data: Nuevo status
        is_admin: Verificación de rol admin
        use_case: Caso de uso inyectado
        
    Returns:
        Orden actualizada
        
    Raises:
        400 Bad Request: Si el cambio de status no es válido
        404 Not Found: Si la orden no existe
        403 Forbidden: Si el usuario no es admin
    """
    try:
        # Ejecutar caso de uso
        order = await use_case.execute(
            order_id=order_id,
            new_status=status_data.status
        )
        
        return order_to_response(order)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating order status: {str(e)}"
        )


# ============================================
# HEALTH CHECK
# ============================================

@router.get(
    "/health/check",
    response_model=MessageResponseSchema,
    tags=["Health"],
    summary="Orders module health check"
)
async def health_check():
    """
    Health check del módulo de órdenes.
    """
    return MessageResponseSchema(message="Orders module is healthy")

