"""
Product Repository Implementation with SQLAlchemy

Implementación concreta del repositorio usando SQLAlchemy ORM.
Elimina completamente las vulnerabilidades de SQL injection.
"""
from typing import List, Optional
from decimal import Decimal
from sqlalchemy import select, and_, or_, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.products.domain.models.product import Product
from src.products.domain.interfaces.repositories import IProductRepository
from src.products.infrastructure.db.models import ProductModel


class ProductRepository(IProductRepository):
    """
    Implementación del repositorio de productos con SQLAlchemy.
    
    Características de seguridad:
    - ORM automáticamente previene SQL injection
    - Prepared statements en todas las queries
    - Type-safe queries con SQLAlchemy
    - No construcción manual de SQL strings
    """
    
    def __init__(self, session: AsyncSession):
        """
        Inicializa el repositorio con una sesión de SQLAlchemy.
        
        Args:
            session: Sesión asíncrona de SQLAlchemy
        """
        self.session = session
    
    async def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        category: Optional[str] = None,
        min_price: Optional[Decimal] = None,
        max_price: Optional[Decimal] = None,
        search: Optional[str] = None
    ) -> List[Product]:
        """
        Obtiene productos con filtros opcionales.
        
        Query segura: SQLAlchemy usa prepared statements automáticamente.
        NO hay posibilidad de SQL injection.
        """
        # Construir query base: solo productos activos
        query = select(ProductModel).where(ProductModel.is_active == True)
        
        # Aplicar filtros de manera segura
        if category is not None:
            # ✅ SEGURO: SQLAlchemy escapa automáticamente
            query = query.where(ProductModel.category == category)
        
        if min_price is not None:
            # ✅ SEGURO: Prepared statement con parámetros
            query = query.where(ProductModel.price >= min_price)
        
        if max_price is not None:
            query = query.where(ProductModel.price <= max_price)
        
        if search is not None:
            # ✅ SEGURO: ilike() usa prepared statements
            # No es posible inyectar SQL aquí
            query = query.where(
                ProductModel.name.ilike(f"%{search}%")
            )
        
        # Ordenar por ID para resultados consistentes
        query = query.order_by(ProductModel.id)
        
        # Paginación segura
        query = query.offset(skip).limit(limit)
        
        # Ejecutar query
        result = await self.session.execute(query)
        db_products = result.scalars().all()
        
        # Mapear SQLAlchemy models a entidades de dominio
        return [self._to_domain(db_product) for db_product in db_products]
    
    async def get_by_id(self, product_id: int) -> Optional[Product]:
        """
        Obtiene un producto por su ID.
        
        Args:
            product_id: ID del producto
            
        Returns:
            Producto encontrado o None
        """
        query = select(ProductModel).where(
            and_(
                ProductModel.id == product_id,
                ProductModel.is_active == True
            )
        )
        
        result = await self.session.execute(query)
        db_product = result.scalar_one_or_none()
        
        if db_product is None:
            return None
        
        return self._to_domain(db_product)
    
    async def create(self, product: Product) -> Product:
        """
        Crea un nuevo producto en la base de datos.
        
        Args:
            product: Entidad de dominio a persistir
            
        Returns:
            Producto creado con ID asignado
        """
        # Mapear entidad de dominio a modelo SQLAlchemy
        db_product = ProductModel(
            name=product.name,
            price=product.price,
            stock=product.stock,
            category=product.category,
            description=product.description,
            is_active=product.is_active
        )
        
        # Agregar a la sesión y hacer flush para obtener el ID
        self.session.add(db_product)
        await self.session.flush()
        await self.session.refresh(db_product)
        
        # Commit será manejado por el contexto de la sesión
        
        return self._to_domain(db_product)
    
    async def update(self, product: Product) -> Product:
        """
        Actualiza un producto existente.
        
        Args:
            product: Entidad de dominio con datos actualizados
            
        Returns:
            Producto actualizado
            
        Raises:
            ValueError: Si el producto no existe
        """
        # Buscar producto existente
        query = select(ProductModel).where(ProductModel.id == product.id)
        result = await self.session.execute(query)
        db_product = result.scalar_one_or_none()
        
        if db_product is None:
            raise ValueError(f"Product with ID {product.id} not found")
        
        # Actualizar campos
        db_product.name = product.name
        db_product.price = product.price
        db_product.stock = product.stock
        db_product.category = product.category
        db_product.description = product.description
        db_product.is_active = product.is_active
        
        # updated_at se actualiza automáticamente por SQLAlchemy (onupdate)
        
        await self.session.flush()
        await self.session.refresh(db_product)
        
        return self._to_domain(db_product)
    
    async def delete(self, product_id: int) -> bool:
        """
        Elimina un producto (soft delete - marca como inactivo).
        
        Args:
            product_id: ID del producto a eliminar
            
        Returns:
            True si se eliminó, False si no existe
        """
        query = select(ProductModel).where(ProductModel.id == product_id)
        result = await self.session.execute(query)
        db_product = result.scalar_one_or_none()
        
        if db_product is None:
            return False
        
        # Soft delete: marcar como inactivo
        db_product.is_active = False
        
        await self.session.flush()
        
        return True
    
    async def exists(self, product_id: int) -> bool:
        """
        Verifica si un producto existe.
        
        Args:
            product_id: ID del producto
            
        Returns:
            True si existe, False en caso contrario
        """
        query = select(func.count()).select_from(ProductModel).where(
            and_(
                ProductModel.id == product_id,
                ProductModel.is_active == True
            )
        )
        
        result = await self.session.execute(query)
        count = result.scalar()
        
        return count > 0
    
    def _to_domain(self, db_product: ProductModel) -> Product:
        """
        Mapea un modelo SQLAlchemy a una entidad de dominio.
        
        Args:
            db_product: Modelo SQLAlchemy
            
        Returns:
            Entidad de dominio Product
        """
        return Product(
            id=db_product.id,
            name=db_product.name,
            price=db_product.price,
            stock=db_product.stock,
            category=db_product.category,
            description=db_product.description,
            is_active=db_product.is_active,
            created_at=db_product.created_at,
            updated_at=db_product.updated_at
        )






