"""
Dependency Injection Container for Orders Module

Contenedor que maneja la creación y configuración de todas las dependencias
del módulo de órdenes.
"""
from sqlalchemy.ext.asyncio import AsyncSession

from src.orders.domain.interfaces.repositories import IOrderRepository
from src.orders.infrastructure.db.repositories.order_repository import OrderRepository
from src.orders.application.create_order import CreateOrderUseCase
from src.orders.application.get_user_orders import GetUserOrdersUseCase
from src.orders.application.get_order_by_id import GetOrderByIdUseCase
from src.orders.application.update_order_status import UpdateOrderStatusUseCase
from src.products.domain.interfaces.repositories import IProductRepository


class OrdersDIContainer:
    """
    Contenedor de Dependency Injection para Orders.
    
    ✅ Centraliza creación de dependencias
    ✅ Facilita testing (mock fácil)
    ✅ Single source of truth
    """
    
    @staticmethod
    def get_repository(session: AsyncSession) -> IOrderRepository:
        """
        Factory para el repositorio de órdenes.
        
        Args:
            session: Sesión async de SQLAlchemy
            
        Returns:
            Instancia de OrderRepository
        """
        return OrderRepository(session)
    
    @staticmethod
    def get_create_order_use_case(
        order_repository: IOrderRepository,
        product_repository: IProductRepository
    ) -> CreateOrderUseCase:
        """
        Factory para CreateOrderUseCase.
        
        Args:
            order_repository: Repositorio de órdenes
            product_repository: Repositorio de productos (para validar stock)
            
        Returns:
            Instancia de CreateOrderUseCase
        """
        return CreateOrderUseCase(order_repository, product_repository)
    
    @staticmethod
    def get_get_user_orders_use_case(
        repository: IOrderRepository
    ) -> GetUserOrdersUseCase:
        """
        Factory para GetUserOrdersUseCase.
        
        Args:
            repository: Repositorio de órdenes
            
        Returns:
            Instancia de GetUserOrdersUseCase
        """
        return GetUserOrdersUseCase(repository)
    
    @staticmethod
    def get_get_order_by_id_use_case(
        repository: IOrderRepository
    ) -> GetOrderByIdUseCase:
        """
        Factory para GetOrderByIdUseCase.
        
        Args:
            repository: Repositorio de órdenes
            
        Returns:
            Instancia de GetOrderByIdUseCase
        """
        return GetOrderByIdUseCase(repository)
    
    @staticmethod
    def get_update_order_status_use_case(
        repository: IOrderRepository
    ) -> UpdateOrderStatusUseCase:
        """
        Factory para UpdateOrderStatusUseCase.
        
        Args:
            repository: Repositorio de órdenes
            
        Returns:
            Instancia de UpdateOrderStatusUseCase
        """
        return UpdateOrderStatusUseCase(repository)

