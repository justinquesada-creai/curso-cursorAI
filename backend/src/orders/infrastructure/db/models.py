"""
SQLAlchemy ORM Models for Orders

Models de base de datos para órdenes y order items.
Separados de las entidades de dominio.
"""
from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, DateTime, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from src.shared.database import Base
from src.orders.domain.models.order import OrderStatus


class OrderModel(Base):
    """
    SQLAlchemy ORM Model para Order.
    
    Tabla: orders
    
    Relaciones:
    - user: Relación con UserModel (many-to-one)
    - items: Relación con OrderItemModel (one-to-many)
    """
    __tablename__ = "orders"
    
    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign Keys
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Fields
    total = Column(Numeric(10, 2), nullable=False)
    status = Column(
        SQLEnum(OrderStatus),
        nullable=False,
        default=OrderStatus.PENDING,
        index=True
    )
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, onupdate=func.now())
    
    # Relationships
    # user = relationship("UserModel", back_populates="orders")  # Agregar después en UserModel
    items = relationship(
        "OrderItemModel",
        back_populates="order",
        cascade="all, delete-orphan",  # Si se borra orden, se borran items
        lazy="joined"  # Cargar items automáticamente
    )


class OrderItemModel(Base):
    """
    SQLAlchemy ORM Model para OrderItem.
    
    Tabla: order_items
    
    Relaciones:
    - order: Relación con OrderModel (many-to-one)
    - product: Relación con ProductModel (many-to-one)
    """
    __tablename__ = "order_items"
    
    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign Keys
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False, index=True)
    
    # Fields
    quantity = Column(Integer, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)  # Precio al momento de la compra
    product_name = Column(String(255), nullable=False)  # Snapshot del nombre
    
    # Relationships
    order = relationship("OrderModel", back_populates="items")
    # product = relationship("ProductModel")  # Relación con Product (read-only)

