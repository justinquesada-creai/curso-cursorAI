"""
SQLAlchemy Models for Products

Define los modelos ORM para la persistencia en base de datos.
Separados de las entidades de dominio para mantener la independencia de frameworks.
"""
from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime, Index
from sqlalchemy.sql import func
from src.shared.database import Base


class ProductModel(Base):
    """
    SQLAlchemy Model para la tabla products.
    
    Este modelo es específico de la infraestructura y está separado
    de la entidad de dominio Product para mantener la independencia.
    
    Features:
    - Usa Numeric(10, 2) para precios (precisión exacta)
    - Indexes en campos frecuentemente consultados
    - Timestamps automáticos (created_at, updated_at)
    - Soft delete con campo is_active
    """
    __tablename__ = "products"
    
    # Primary Key
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # Product Information
    name = Column(
        String(255),
        nullable=False,
        index=True,
        comment="Nombre del producto"
    )
    
    price = Column(
        Numeric(10, 2),  # Hasta 999,999.99
        nullable=False,
        comment="Precio del producto (Decimal para precisión)"
    )
    
    stock = Column(
        Integer,
        nullable=False,
        default=0,
        comment="Cantidad disponible en inventario"
    )
    
    category = Column(
        String(100),
        nullable=False,
        index=True,
        comment="Categoría del producto"
    )
    
    description = Column(
        String(1000),
        nullable=False,
        default="",
        comment="Descripción detallada del producto"
    )
    
    # Status
    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
        index=True,
        comment="Indica si el producto está activo (soft delete)"
    )
    
    # Timestamps
    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Fecha de creación"
    )
    
    updated_at = Column(
        DateTime,
        nullable=True,
        onupdate=func.now(),
        comment="Fecha de última actualización"
    )
    
    # Indexes compuestos para mejorar queries frecuentes
    __table_args__ = (
        Index('idx_active_category', 'is_active', 'category'),
        Index('idx_active_price', 'is_active', 'price'),
    )
    
    def __repr__(self):
        return f"<ProductModel(id={self.id}, name='{self.name}', price={self.price})>"



