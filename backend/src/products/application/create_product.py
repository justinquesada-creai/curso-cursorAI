"""
Create Product Use Case

Caso de uso para crear un nuevo producto en el sistema.
"""
from decimal import Decimal
from ..domain.models.product import Product
from ..domain.interfaces.repositories import IProductRepository


class CreateProductUseCase:
    """
    Caso de uso: Crear un producto.
    
    Responsabilidades:
    - Validar datos de entrada
    - Crear entidad de dominio Product
    - Persistir usando el repositorio
    
    Este use case es independiente de FastAPI, Flask, o cualquier framework web.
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
        name: str,
        price: Decimal,
        stock: int,
        category: str,
        description: str = ""
    ) -> Product:
        """
        Ejecuta el caso de uso de creación de producto.
        
        Args:
            name: Nombre del producto
            price: Precio del producto (Decimal para precisión)
            stock: Cantidad en stock
            category: Categoría del producto
            description: Descripción opcional del producto
            
        Returns:
            Producto creado con su ID asignado
            
        Raises:
            ValueError: Si los datos no son válidos (validación de dominio)
        """
        # 1. Crear entidad de dominio (las validaciones se ejecutan automáticamente)
        product = Product(
            id=None,  # El ID será asignado por el repositorio
            name=name.strip(),
            price=price,
            stock=stock,
            category=category.strip(),
            description=description.strip(),
            is_active=True
        )
        
        # 2. Persistir usando el repositorio
        created_product = await self.repository.create(product)
        
        return created_product



