"""
Order Repository Interface

Interface (contrato) para el repositorio de órdenes.
El dominio define qué necesita, la infraestructura lo implementa.
"""
from abc import ABC, abstractmethod
from typing import List, Optional
from ..models.order import Order, OrderStatus


class IOrderRepository(ABC):
    """
    Interface del repositorio de órdenes.
    
    ✅ Abstracción: El dominio no conoce SQLAlchemy
    ✅ Testeable: Fácil crear mocks
    ✅ Flexible: Cambiar DB sin tocar dominio
    """
    
    @abstractmethod
    async def create(self, order: Order) -> Order:
        """
        Crea una nueva orden con sus items.
        
        Args:
            order: Orden a crear (con sus items)
            
        Returns:
            Orden creada con ID asignado
            
        Notes:
            - Debe guardar la orden y todos sus items en una transacción
            - Si falla alguno, debe hacer rollback completo
        """
        pass
    
    @abstractmethod
    async def get_by_id(self, order_id: int) -> Optional[Order]:
        """
        Obtiene una orden por su ID.
        
        Args:
            order_id: ID de la orden
            
        Returns:
            Orden con sus items, o None si no existe
        """
        pass
    
    @abstractmethod
    async def get_by_user(
        self,
        user_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> List[Order]:
        """
        Obtiene las órdenes de un usuario específico.
        
        Args:
            user_id: ID del usuario
            skip: Cantidad de órdenes a saltar (paginación)
            limit: Límite de órdenes a retornar
            
        Returns:
            Lista de órdenes del usuario (ordenadas por fecha desc)
        """
        pass
    
    @abstractmethod
    async def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        status: Optional[OrderStatus] = None
    ) -> List[Order]:
        """
        Obtiene todas las órdenes (para admin).
        
        Args:
            skip: Cantidad de órdenes a saltar
            limit: Límite de órdenes a retornar
            status: Filtrar por status (opcional)
            
        Returns:
            Lista de órdenes (ordenadas por fecha desc)
        """
        pass
    
    @abstractmethod
    async def update_status(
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
            ValueError: Si el cambio de status no es válido
            Exception: Si la orden no existe
        """
        pass
    
    @abstractmethod
    async def exists(self, order_id: int) -> bool:
        """
        Verifica si existe una orden con el ID dado.
        
        Args:
            order_id: ID de la orden
            
        Returns:
            True si existe, False si no
        """
        pass
    
    @abstractmethod
    async def count_by_user(self, user_id: int) -> int:
        """
        Cuenta las órdenes de un usuario.
        
        Args:
            user_id: ID del usuario
            
        Returns:
            Cantidad de órdenes del usuario
        """
        pass

