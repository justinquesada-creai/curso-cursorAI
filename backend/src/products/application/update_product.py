"""
Update Product Use Case

Caso de uso para actualizar un producto existente.
"""
from typing import Optional
from decimal import Decimal
from ..domain.models.product import Product
from ..domain.interfaces.repositories import IProductRepository


class UpdateProductUseCase:
    """
    Caso de uso: Actualizar un producto existente.
    
    Responsabilidades:
    - Validar que el producto existe
    - Crear entidad actualizada con validaciones
    - Persistir cambios usando el repositorio
    """
    
    def __init__(self, repository: IProductRepository):
        """
        Inicializa el caso de uso con sus dependencias.
        
        Args:
            repository: Implementación del repositorio de productos
        """
        self.repository = repository
    
    async def execute(
        self,
        product_id: int,
        name: Optional[str] = None,
        price: Optional[Decimal] = None,
        stock: Optional[int] = None,
        category: Optional[str] = None,
        description: Optional[str] = None,
        is_active: Optional[bool] = None
    ) -> Product:
        """
        Ejecuta el caso de uso de actualización de producto.
        
        Permite actualización parcial: solo los campos proporcionados se actualizan.
        
        Args:
            product_id: ID del producto a actualizar
            name: Nuevo nombre (opcional)
            price: Nuevo precio (opcional)
            stock: Nuevo stock (opcional)
            category: Nueva categoría (opcional)
            description: Nueva descripción (opcional)
            is_active: Nuevo estado activo (opcional)
            
        Returns:
            Producto actualizado
            
        Raises:
            ValueError: Si el producto no existe o los datos no son válidos
        """
        # Validar ID
        if product_id <= 0:
            raise ValueError("Product ID must be greater than 0")
        
        # Obtener producto existente
        existing_product = await self.repository.get_by_id(product_id)
        if existing_product is None:
            raise ValueError(f"Product with ID {product_id} not found")
        
        # Actualizar solo los campos proporcionados
        updated_name = name.strip() if name is not None else existing_product.name
        updated_price = price if price is not None else existing_product.price
        updated_stock = stock if stock is not None else existing_product.stock
        updated_category = category.strip() if category is not None else existing_product.category
        updated_description = description.strip() if description is not None else existing_product.description
        updated_is_active = is_active if is_active is not None else existing_product.is_active
        
        # Crear entidad actualizada (ejecuta validaciones de dominio)
        updated_product = Product(
            id=product_id,
            name=updated_name,
            price=updated_price,
            stock=updated_stock,
            category=updated_category,
            description=updated_description,
            is_active=updated_is_active,
            created_at=existing_product.created_at,
            updated_at=None  # Se actualizará en el repositorio
        )
        
        # Persistir cambios
        result = await self.repository.update(updated_product)
        
        return result



