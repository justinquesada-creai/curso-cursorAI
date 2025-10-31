"""
Create Order Use Case

Caso de uso para crear una nueva orden.
Incluye validación de stock y actualización de inventario.
"""
from typing import List, Dict
from decimal import Decimal

from src.orders.domain.models.order import Order, OrderStatus
from src.orders.domain.models.order_item import OrderItem
from src.orders.domain.interfaces.repositories import IOrderRepository
from src.products.domain.interfaces.repositories import IProductRepository


class CreateOrderInput:
    """
    Input para crear una orden.
    
    items: Lista de {product_id, quantity}
    """
    def __init__(self, user_id: int, items: List[Dict[str, int]]):
        self.user_id = user_id
        self.items = items  # [{"product_id": 1, "quantity": 2}, ...]


class CreateOrderUseCase:
    """
    Caso de uso: Crear una orden.
    
    Responsabilidades:
    1. Validar que todos los productos existan
    2. Validar que haya stock suficiente
    3. Calcular total de la orden
    4. Crear entidad Order con items
    5. Actualizar stock de productos
    6. Persistir orden en BD
    
    ⚠️ IMPORTANTE: Usar transacciones para evitar inconsistencias
    """
    
    def __init__(
        self,
        order_repository: IOrderRepository,
        product_repository: IProductRepository
    ):
        """
        Inicializa el caso de uso.
        
        Args:
            order_repository: Repositorio de órdenes
            product_repository: Repositorio de productos (para validar stock)
        """
        self.order_repository = order_repository
        self.product_repository = product_repository
    
    async def execute(self, input_data: CreateOrderInput) -> Order:
        """
        Ejecuta el caso de uso de crear orden.
        
        Args:
            input_data: Datos de entrada (user_id, items)
            
        Returns:
            Orden creada
            
        Raises:
            ValueError: Si hay problemas de validación o stock
        """
        # 1. Validar que haya items
        if not input_data.items or len(input_data.items) == 0:
            raise ValueError("Order must have at least one item")
        
        # 2. Validar y preparar items
        order_items: List[OrderItem] = []
        total = Decimal("0")
        
        for item_data in input_data.items:
            product_id = item_data.get("product_id")
            quantity = item_data.get("quantity")
            
            if not product_id or not quantity:
                raise ValueError("Each item must have product_id and quantity")
            
            if quantity <= 0:
                raise ValueError(f"Quantity for product {product_id} must be greater than 0")
            
            # 3. Obtener producto y validar existencia
            product = await self.product_repository.get_by_id(product_id)
            if not product:
                raise ValueError(f"Product {product_id} not found")
            
            # 4. Validar que el producto esté activo
            if not product.is_active:
                raise ValueError(f"Product {product.name} is not available")
            
            # 5. Validar stock suficiente
            if product.stock < quantity:
                raise ValueError(
                    f"Insufficient stock for {product.name}. "
                    f"Available: {product.stock}, Requested: {quantity}"
                )
            
            # 6. Crear OrderItem (guardamos precio actual del producto)
            order_item = OrderItem(
                id=None,
                order_id=None,  # Se asigna después
                product_id=product.id,
                quantity=quantity,
                price=product.price,  # Precio al momento de la compra
                product_name=product.name  # Snapshot del nombre
            )
            
            order_items.append(order_item)
            
            # 7. Sumar al total
            total += order_item.get_subtotal()
            
            # 8. Actualizar stock del producto (reducir)
            product.stock -= quantity
            await self.product_repository.update(product)
        
        # 9. Crear entidad Order
        order = Order(
            id=None,
            user_id=input_data.user_id,
            total=total,
            status=OrderStatus.PENDING,
            items=order_items
        )
        
        # 10. Persistir orden (esto guarda también los items)
        created_order = await self.order_repository.create(order)
        
        return created_order

