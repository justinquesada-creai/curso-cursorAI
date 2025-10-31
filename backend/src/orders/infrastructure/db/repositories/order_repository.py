"""
Order Repository Implementation with SQLAlchemy

Implementación concreta del repositorio usando SQLAlchemy ORM.
"""
from typing import List, Optional
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from src.orders.domain.models.order import Order, OrderStatus
from src.orders.domain.models.order_item import OrderItem
from src.orders.domain.interfaces.repositories import IOrderRepository
from src.orders.infrastructure.db.models import OrderModel, OrderItemModel


class OrderRepository(IOrderRepository):
    """
    Implementación del repositorio de órdenes con SQLAlchemy.
    
    ✅ Queries seguras (ORM, no SQL injection)
    ✅ Transacciones manejadas correctamente
    ✅ Mapeo Domain ↔ DB Models
    """
    
    def __init__(self, session: AsyncSession):
        """
        Inicializa el repositorio.
        
        Args:
            session: Sesión async de SQLAlchemy
        """
        self.session = session
    
    async def create(self, order: Order) -> Order:
        """
        Crea una nueva orden con sus items.
        
        La transacción se maneja desde el use case o el caller.
        """
        # 1. Crear OrderModel desde entity
        order_model = OrderModel(
            user_id=order.user_id,
            total=order.total,
            status=order.status
        )
        
        # 2. Agregar items
        for item in order.items:
            item_model = OrderItemModel(
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.price,
                product_name=item.product_name
            )
            order_model.items.append(item_model)
        
        # 3. Guardar en BD
        self.session.add(order_model)
        await self.session.flush()  # Flush para obtener el ID
        await self.session.refresh(order_model)  # Refresh para cargar relationships
        
        # 4. Mapear a domain entity
        return self._to_domain(order_model)
    
    async def get_by_id(self, order_id: int) -> Optional[Order]:
        """Obtiene una orden por ID con sus items"""
        query = (
            select(OrderModel)
            .where(OrderModel.id == order_id)
            .options(joinedload(OrderModel.items))  # Eager load items
        )
        
        result = await self.session.execute(query)
        order_model = result.scalar_one_or_none()
        
        if not order_model:
            return None
        
        return self._to_domain(order_model)
    
    async def get_by_user(
        self,
        user_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> List[Order]:
        """Obtiene órdenes de un usuario"""
        query = (
            select(OrderModel)
            .where(OrderModel.user_id == user_id)
            .options(joinedload(OrderModel.items))
            .order_by(OrderModel.created_at.desc())  # Más recientes primero
            .offset(skip)
            .limit(limit)
        )
        
        result = await self.session.execute(query)
        order_models = result.scalars().unique().all()
        
        return [self._to_domain(om) for om in order_models]
    
    async def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        status: Optional[OrderStatus] = None
    ) -> List[Order]:
        """Obtiene todas las órdenes (para admin)"""
        query = (
            select(OrderModel)
            .options(joinedload(OrderModel.items))
            .order_by(OrderModel.created_at.desc())
        )
        
        # Filtrar por status si se proporciona
        if status:
            query = query.where(OrderModel.status == status)
        
        query = query.offset(skip).limit(limit)
        
        result = await self.session.execute(query)
        order_models = result.scalars().unique().all()
        
        return [self._to_domain(om) for om in order_models]
    
    async def update_status(
        self,
        order_id: int,
        new_status: OrderStatus
    ) -> Order:
        """
        Actualiza el status de una orden.
        
        Validaciones de negocio se hacen en el Use Case o en la entidad.
        """
        # 1. Obtener orden
        order = await self.get_by_id(order_id)
        if not order:
            raise ValueError(f"Order {order_id} not found")
        
        # 2. Validar cambio de status (usa lógica del dominio)
        order.update_status(new_status)
        
        # 3. Actualizar en BD
        query = select(OrderModel).where(OrderModel.id == order_id)
        result = await self.session.execute(query)
        order_model = result.scalar_one()
        
        order_model.status = new_status
        await self.session.flush()
        
        # 4. Retornar entidad actualizada
        return order
    
    async def exists(self, order_id: int) -> bool:
        """Verifica si existe una orden"""
        query = select(func.count()).select_from(OrderModel).where(OrderModel.id == order_id)
        result = await self.session.execute(query)
        count = result.scalar()
        return count > 0
    
    async def count_by_user(self, user_id: int) -> int:
        """Cuenta las órdenes de un usuario"""
        query = (
            select(func.count())
            .select_from(OrderModel)
            .where(OrderModel.user_id == user_id)
        )
        result = await self.session.execute(query)
        return result.scalar()
    
    # ============================================================
    # MAPPERS: Domain Entity ↔ DB Model
    # ============================================================
    
    def _to_domain(self, order_model: OrderModel) -> Order:
        """
        Convierte OrderModel (SQLAlchemy) → Order (Domain Entity).
        
        Args:
            order_model: Modelo de SQLAlchemy
            
        Returns:
            Entidad de dominio
        """
        # Mapear items
        items = [
            OrderItem(
                id=item.id,
                order_id=item.order_id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.price,
                product_name=item.product_name
            )
            for item in order_model.items
        ]
        
        # Crear Order entity
        return Order(
            id=order_model.id,
            user_id=order_model.user_id,
            total=order_model.total,
            status=order_model.status,
            items=items,
            created_at=order_model.created_at,
            updated_at=order_model.updated_at
        )

