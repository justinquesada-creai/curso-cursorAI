"""
Dashboard Statistics API

Endpoint para obtener métricas agregadas del sistema.
Solo accesible para administradores.
"""
from decimal import Decimal
from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from src.shared.database import get_db_session
from src.shared.middleware.auth import require_admin
from src.users.domain.models.user import User
from src.products.infrastructure.db.models import ProductModel
from src.orders.infrastructure.db.models import OrderModel, OrderItemModel
from src.users.infrastructure.db.models import UserModel
from src.orders.domain.models.order import OrderStatus


# ============================================
# SCHEMAS
# ============================================

class OrderSummary(BaseModel):
    """Resumen de una orden para el dashboard"""
    id: int
    user_id: int
    user_email: str
    total_amount: Decimal
    status: str
    created_at: str
    items_count: int
    
    class Config:
        from_attributes = True


class DashboardStats(BaseModel):
    """Estadísticas del dashboard"""
    # Métricas principales
    total_revenue: Decimal
    total_orders: int
    total_products: int
    total_users: int
    
    # Órdenes por estado
    pending_orders: int
    completed_orders: int
    cancelled_orders: int
    
    # Productos
    products_in_stock: int
    products_out_of_stock: int
    
    # Usuarios
    active_users: int
    inactive_users: int
    admin_users: int
    customer_users: int
    
    # Últimas órdenes
    recent_orders: List[OrderSummary]


# ============================================
# ROUTER
# ============================================

router = APIRouter(
    prefix="/dashboard",
    tags=["Admin Dashboard"]
)


# ============================================
# ENDPOINTS
# ============================================

@router.get(
    "/stats",
    response_model=DashboardStats,
    summary="Get Dashboard Statistics",
    description=(
        "Obtiene estadísticas agregadas del sistema.\n\n"
        "**Incluye**:\n"
        "- Total revenue (suma de todas las órdenes completadas)\n"
        "- Total de órdenes, productos, usuarios\n"
        "- Órdenes por estado (pending/completed/cancelled)\n"
        "- Productos en stock vs. agotados\n"
        "- Usuarios activos vs. inactivos\n"
        "- Últimas 10 órdenes\n\n"
        "**Authentication:** Required\n"
        "**Authorization:** Admin only"
    )
)
async def get_dashboard_stats(
    admin_user: User = Depends(require_admin),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Obtiene estadísticas del dashboard (solo admin).
    
    Args:
        admin_user: Usuario admin autenticado
        session: Database session
        
    Returns:
        Estadísticas agregadas del sistema
    """
    try:
        # ============================================
        # 1. REVENUE (suma de órdenes completadas)
        # ============================================
        revenue_query = select(
            func.coalesce(func.sum(OrderModel.total_amount), 0)
        ).where(
            OrderModel.status == OrderStatus.COMPLETED
        )
        revenue_result = await session.execute(revenue_query)
        total_revenue = revenue_result.scalar_one()
        
        # ============================================
        # 2. TOTAL COUNTS
        # ============================================
        
        # Total órdenes
        orders_count_query = select(func.count(OrderModel.id))
        orders_count_result = await session.execute(orders_count_query)
        total_orders = orders_count_result.scalar_one()
        
        # Total productos
        products_count_query = select(func.count(ProductModel.id))
        products_count_result = await session.execute(products_count_query)
        total_products = products_count_result.scalar_one()
        
        # Total usuarios
        users_count_query = select(func.count(UserModel.id))
        users_count_result = await session.execute(users_count_query)
        total_users = users_count_result.scalar_one()
        
        # ============================================
        # 3. ORDERS BY STATUS
        # ============================================
        
        # Pending orders
        pending_query = select(func.count(OrderModel.id)).where(
            OrderModel.status == OrderStatus.PENDING
        )
        pending_result = await session.execute(pending_query)
        pending_orders = pending_result.scalar_one()
        
        # Completed orders
        completed_query = select(func.count(OrderModel.id)).where(
            OrderModel.status == OrderStatus.COMPLETED
        )
        completed_result = await session.execute(completed_query)
        completed_orders = completed_result.scalar_one()
        
        # Cancelled orders
        cancelled_query = select(func.count(OrderModel.id)).where(
            OrderModel.status == OrderStatus.CANCELLED
        )
        cancelled_result = await session.execute(cancelled_query)
        cancelled_orders = cancelled_result.scalar_one()
        
        # ============================================
        # 4. PRODUCTS STOCK
        # ============================================
        
        # Productos con stock
        in_stock_query = select(func.count(ProductModel.id)).where(
            and_(
                ProductModel.stock > 0,
                ProductModel.is_active == True
            )
        )
        in_stock_result = await session.execute(in_stock_query)
        products_in_stock = in_stock_result.scalar_one()
        
        # Productos sin stock
        out_of_stock_query = select(func.count(ProductModel.id)).where(
            and_(
                ProductModel.stock == 0,
                ProductModel.is_active == True
            )
        )
        out_of_stock_result = await session.execute(out_of_stock_query)
        products_out_of_stock = out_of_stock_result.scalar_one()
        
        # ============================================
        # 5. USERS BY STATUS AND ROLE
        # ============================================
        
        # Usuarios activos
        active_users_query = select(func.count(UserModel.id)).where(
            UserModel.is_active == True
        )
        active_users_result = await session.execute(active_users_query)
        active_users = active_users_result.scalar_one()
        
        # Usuarios inactivos
        inactive_users_query = select(func.count(UserModel.id)).where(
            UserModel.is_active == False
        )
        inactive_users_result = await session.execute(inactive_users_query)
        inactive_users = inactive_users_result.scalar_one()
        
        # Admin users
        admin_users_query = select(func.count(UserModel.id)).where(
            UserModel.role == "admin"
        )
        admin_users_result = await session.execute(admin_users_query)
        admin_users = admin_users_result.scalar_one()
        
        # Customer users
        customer_users_query = select(func.count(UserModel.id)).where(
            UserModel.role == "customer"
        )
        customer_users_result = await session.execute(customer_users_query)
        customer_users = customer_users_result.scalar_one()
        
        # ============================================
        # 6. RECENT ORDERS (últimas 10)
        # ============================================
        
        recent_orders_query = (
            select(OrderModel, UserModel, func.count(OrderItemModel.id))
            .join(UserModel, OrderModel.user_id == UserModel.id)
            .outerjoin(OrderItemModel, OrderModel.id == OrderItemModel.order_id)
            .group_by(OrderModel.id, UserModel.id)
            .order_by(OrderModel.created_at.desc())
            .limit(10)
        )
        recent_orders_result = await session.execute(recent_orders_query)
        recent_orders_data = recent_orders_result.all()
        
        recent_orders = [
            OrderSummary(
                id=order.id,
                user_id=order.user_id,
                user_email=user.email,
                total_amount=order.total_amount,
                status=order.status.value,
                created_at=order.created_at.isoformat() if order.created_at else "",
                items_count=items_count
            )
            for order, user, items_count in recent_orders_data
        ]
        
        # ============================================
        # 7. BUILD RESPONSE
        # ============================================
        
        stats = DashboardStats(
            # Métricas principales
            total_revenue=Decimal(str(total_revenue)),
            total_orders=total_orders,
            total_products=total_products,
            total_users=total_users,
            
            # Órdenes por estado
            pending_orders=pending_orders,
            completed_orders=completed_orders,
            cancelled_orders=cancelled_orders,
            
            # Productos
            products_in_stock=products_in_stock,
            products_out_of_stock=products_out_of_stock,
            
            # Usuarios
            active_users=active_users,
            inactive_users=inactive_users,
            admin_users=admin_users,
            customer_users=customer_users,
            
            # Últimas órdenes
            recent_orders=recent_orders
        )
        
        return stats
        
    except Exception as e:
        print(f"Error getting dashboard stats: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving dashboard statistics"
        )

