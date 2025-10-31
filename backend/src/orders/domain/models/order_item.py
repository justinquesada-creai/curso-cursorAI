"""
OrderItem Domain Entity

Entidad de dominio para OrderItem (Item de una orden).
Representa un producto dentro de una orden con cantidad y precio.
"""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional


@dataclass
class OrderItem:
    """
    Entidad OrderItem - Representa un item dentro de una orden.
    
    ¿Por qué guardamos el precio aquí?
    - El precio del producto puede cambiar con el tiempo
    - Necesitamos mantener el precio al momento de la compra
    - Así podemos mostrar el historial correcto
    
    Reglas de negocio:
    - La cantidad debe ser mayor a 0
    - El precio debe ser mayor a 0
    """
    id: Optional[int]
    order_id: Optional[int]  # FK a Order
    product_id: int           # FK a Product
    quantity: int
    price: Decimal            # Precio al momento de la compra
    product_name: str         # Snapshot del nombre del producto
    
    def __post_init__(self):
        """Validaciones de negocio"""
        # Validar cantidad
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        
        # Validar precio
        if self.price <= 0:
            raise ValueError("Price must be greater than 0")
        
        # Validar product_name
        if not self.product_name or not self.product_name.strip():
            raise ValueError("Product name is required")
    
    def get_subtotal(self) -> Decimal:
        """
        Calcula el subtotal de este item.
        
        Returns:
            Decimal: price * quantity
        """
        return self.price * self.quantity
    
    def update_quantity(self, new_quantity: int) -> None:
        """
        Actualiza la cantidad del item.
        
        Args:
            new_quantity: Nueva cantidad
            
        Raises:
            ValueError: Si la cantidad es inválida
        """
        if new_quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        
        self.quantity = new_quantity

