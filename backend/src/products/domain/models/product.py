"""
Product Domain Entity

Entidad de dominio que representa un producto en el sistema.
Contiene las reglas de negocio fundamentales.
"""
from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class Product:
    """
    Entidad de dominio Product.
    
    Representa un producto en el negocio con todas sus propiedades
    y validaciones de negocio encapsuladas.
    
    Attributes:
        id: Identificador único del producto (None para productos nuevos)
        name: Nombre del producto
        price: Precio del producto (Decimal para precisión exacta)
        stock: Cantidad disponible en inventario
        category: Categoría del producto
        description: Descripción detallada
        is_active: Indica si el producto está activo/visible
        created_at: Fecha de creación
        updated_at: Fecha de última actualización
    """
    id: Optional[int]
    name: str
    price: Decimal
    stock: int
    category: str
    description: str
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """
        Validaciones de dominio ejecutadas automáticamente
        después de la inicialización del objeto.
        
        Raises:
            ValueError: Si alguna validación de negocio falla
        """
        self._validate()
    
    def _validate(self):
        """Ejecuta todas las validaciones de negocio"""
        if not self.name or not self.name.strip():
            raise ValueError("Product name is required and cannot be empty")
        
        if len(self.name.strip()) < 3:
            raise ValueError("Product name must be at least 3 characters long")
        
        if len(self.name) > 255:
            raise ValueError("Product name cannot exceed 255 characters")
        
        if self.price <= 0:
            raise ValueError("Price must be greater than 0")
        
        if self.price > Decimal("999999.99"):
            raise ValueError("Price cannot exceed 999,999.99")
        
        if self.stock < 0:
            raise ValueError("Stock cannot be negative")
        
        if not self.category or not self.category.strip():
            raise ValueError("Product category is required")
        
        if len(self.category) > 100:
            raise ValueError("Category name cannot exceed 100 characters")
        
        if len(self.description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")
    
    def update_stock(self, quantity: int) -> None:
        """
        Actualiza el stock del producto.
        
        Args:
            quantity: Nueva cantidad de stock
            
        Raises:
            ValueError: Si la cantidad es negativa
        """
        if quantity < 0:
            raise ValueError("Stock cannot be negative")
        self.stock = quantity
    
    def reduce_stock(self, quantity: int) -> None:
        """
        Reduce el stock del producto (por ejemplo, al realizar una venta).
        
        Args:
            quantity: Cantidad a reducir
            
        Raises:
            ValueError: Si no hay suficiente stock o cantidad es negativa
        """
        if quantity <= 0:
            raise ValueError("Quantity to reduce must be positive")
        
        if quantity > self.stock:
            raise ValueError(
                f"Insufficient stock. Available: {self.stock}, Requested: {quantity}"
            )
        
        self.stock -= quantity
    
    def increase_stock(self, quantity: int) -> None:
        """
        Incrementa el stock del producto.
        
        Args:
            quantity: Cantidad a incrementar
            
        Raises:
            ValueError: Si la cantidad es negativa o cero
        """
        if quantity <= 0:
            raise ValueError("Quantity to increase must be positive")
        
        self.stock += quantity
    
    def deactivate(self) -> None:
        """Desactiva el producto (soft delete)"""
        self.is_active = False
    
    def activate(self) -> None:
        """Activa el producto"""
        self.is_active = True
    
    def is_available(self) -> bool:
        """
        Verifica si el producto está disponible para la venta.
        
        Returns:
            True si el producto está activo y tiene stock, False en caso contrario
        """
        return self.is_active and self.stock > 0


