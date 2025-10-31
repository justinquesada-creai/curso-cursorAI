"""
FastAPI Endpoints for Products

Thin controllers: solo manejan HTTP requests/responses.
Toda la lógica de negocio está en los Use Cases.
"""
from typing import Optional, List, Dict, Any
from decimal import Decimal
from fastapi import APIRouter, HTTPException, Depends, Query, status

from src.products.application.create_product import CreateProductUseCase
from src.products.application.get_products import GetProductsUseCase
from src.products.application.get_product_by_id import GetProductByIdUseCase
from src.products.application.update_product import UpdateProductUseCase
from src.products.application.delete_product import DeleteProductUseCase
from .schemas import (
    ProductCreateSchema,
    ProductUpdateSchema,
    ProductResponseSchema,
    ProductListResponseSchema,
    MessageResponseSchema
)
from .dependencies import (
    get_create_product_use_case,
    get_get_products_use_case,
    get_get_product_by_id_use_case,
    get_update_product_use_case,
    get_delete_product_use_case
)
from src.shared.middleware.auth import require_admin
from src.users.domain.models.user import User


router = APIRouter(prefix="/products", tags=["Products"])


@router.get(
    "/",
    response_model=ProductListResponseSchema,
    summary="Get all products",
    description="Retrieve a list of products with optional filters"
)
async def get_products(
    category: Optional[str] = Query(None, description="Filter by category"),
    min_price: Optional[Decimal] = Query(None, ge=0, description="Minimum price"),
    max_price: Optional[Decimal] = Query(None, ge=0, description="Maximum price"),
    search: Optional[str] = Query(None, description="Search in product name"),
    skip: int = Query(0, ge=0, description="Number of products to skip"),
    limit: int = Query(20, ge=1, le=100, description="Maximum number of products to return"),
    use_case: GetProductsUseCase = Depends(get_get_products_use_case)
):
    """
    Get all products with optional filters.
    
    - **category**: Filter by product category
    - **min_price**: Minimum price filter
    - **max_price**: Maximum price filter
    - **search**: Search term for product name
    - **skip**: Pagination offset
    - **limit**: Maximum results (1-100)
    """
    try:
        products = await use_case.execute(
            skip=skip,
            limit=limit,
            category=category,
            min_price=min_price,
            max_price=max_price,
            search=search
        )
        
        # Convertir entidades de dominio a schemas de respuesta
        product_responses = [
            ProductResponseSchema.model_validate(product) 
            for product in products
        ]
        
        return ProductListResponseSchema(
            products=product_responses,
            total=len(product_responses),
            skip=skip,
            limit=limit
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.get(
    "/{product_id}",
    response_model=ProductResponseSchema,
    summary="Get product by ID",
    description="Retrieve a single product by its ID"
)
async def get_product(
    product_id: int,
    use_case: GetProductByIdUseCase = Depends(get_get_product_by_id_use_case)
):
    """
    Get a single product by ID.
    
    - **product_id**: ID of the product to retrieve
    """
    try:
        product = await use_case.execute(product_id)
        
        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with ID {product_id} not found"
            )
        
        return ProductResponseSchema.model_validate(product)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.post(
    "/",
    response_model=ProductResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
    description="Create a new product in the system"
)
async def create_product(
    product_data: ProductCreateSchema,
    admin_user: User = Depends(require_admin),
    use_case: CreateProductUseCase = Depends(get_create_product_use_case)
):
    """
    Create a new product.
    
    - **name**: Product name (3-255 characters)
    - **price**: Product price (> 0, max 999,999.99)
    - **stock**: Available stock (>= 0)
    - **category**: Product category
    - **description**: Product description (optional, max 1000 chars)
    """
    try:
        product = await use_case.execute(
            name=product_data.name,
            price=product_data.price,
            stock=product_data.stock,
            category=product_data.category,
            description=product_data.description
        )
        
        return ProductResponseSchema.model_validate(product)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.put(
    "/{product_id}",
    response_model=ProductResponseSchema,
    summary="Update a product",
    description="Update an existing product (partial update supported)"
)
async def update_product(
    product_id: int,
    product_data: ProductUpdateSchema,
    admin_user: User = Depends(require_admin),
    use_case: UpdateProductUseCase = Depends(get_update_product_use_case)
):
    """
    Update an existing product.
    
    Supports partial updates: only provided fields will be updated.
    
    - **product_id**: ID of the product to update
    - **name**: New product name (optional)
    - **price**: New price (optional)
    - **stock**: New stock (optional)
    - **category**: New category (optional)
    - **description**: New description (optional)
    - **is_active**: New active status (optional)
    """
    try:
        product = await use_case.execute(
            product_id=product_id,
            name=product_data.name,
            price=product_data.price,
            stock=product_data.stock,
            category=product_data.category,
            description=product_data.description,
            is_active=product_data.is_active
        )
        
        return ProductResponseSchema.model_validate(product)
        
    except ValueError as e:
        # Could be validation error or product not found
        if "not found" in str(e).lower():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=str(e)
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.delete(
    "/{product_id}",
    response_model=MessageResponseSchema,
    summary="Delete a product",
    description="Delete a product (soft delete - marks as inactive)"
)
async def delete_product(
    product_id: int,
    admin_user: User = Depends(require_admin),
    use_case: DeleteProductUseCase = Depends(get_delete_product_use_case)
):
    """
    Delete a product (soft delete).
    
    The product is not physically deleted from the database,
    it's marked as inactive (is_active = False).
    
    - **product_id**: ID of the product to delete
    """
    try:
        deleted = await use_case.execute(product_id)
        
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with ID {product_id} not found"
            )
        
        return MessageResponseSchema(
            message="Product deleted successfully",
            id=product_id
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


# ============================================
# ADMIN BULK OPERATIONS (Stage 5)
# ============================================

from typing import List, Dict
from pydantic import BaseModel


class BulkUpdatePrice(BaseModel):
    """Schema para actualizar precio de múltiples productos"""
    product_ids: List[int]
    price_adjustment: Decimal  # Positive or negative
    adjustment_type: str  # "add" or "multiply"


class BulkUpdateStock(BaseModel):
    """Schema para actualizar stock de múltiples productos"""
    product_ids: List[int]
    stock_adjustment: int  # Positive or negative
    adjustment_type: str  # "add" or "set"


class BulkOperationResponse(BaseModel):
    """Respuesta de operación bulk"""
    message: str
    affected_products: int
    details: List[Dict[str, Any]] = []


@router.patch(
    "/admin/bulk-update-prices",
    response_model=BulkOperationResponse,
    summary="Bulk Update Product Prices (Admin Only)",
    description=(
        "Actualiza precios de múltiples productos a la vez.\n\n"
        "**Tipos de ajuste**:\n"
        "- `add`: Agrega/resta un valor fijo (e.g., +10.00)\n"
        "- `multiply`: Multiplica por un factor (e.g., 1.15 = +15%)\n\n"
        "**Authentication:** Required\n"
        "**Authorization:** Admin only"
    ),
    tags=["Admin - Products"]
)
async def bulk_update_prices(
    update_data: BulkUpdatePrice,
    admin_user: User = Depends(require_admin),
    use_case: UpdateProductUseCase = Depends(get_update_product_use_case)
):
    """
    Actualiza precios de múltiples productos (solo admin).
    
    Examples:
    - Add $10 to all: {"product_ids": [1,2,3], "price_adjustment": 10.00, "adjustment_type": "add"}
    - Increase 15%: {"product_ids": [1,2,3], "price_adjustment": 1.15, "adjustment_type": "multiply"}
    - Decrease 10%: {"product_ids": [1,2,3], "price_adjustment": 0.90, "adjustment_type": "multiply"}
    """
    try:
        if update_data.adjustment_type not in ["add", "multiply"]:
            raise ValueError("adjustment_type must be 'add' or 'multiply'")
        
        affected_count = 0
        details = []
        
        for product_id in update_data.product_ids:
            try:
                # Get current product
                get_by_id_use_case = GetProductByIdUseCase(use_case.repository)
                product = await get_by_id_use_case.execute(product_id)
                
                if not product:
                    details.append({"product_id": product_id, "status": "not_found"})
                    continue
                
                # Calculate new price
                if update_data.adjustment_type == "add":
                    new_price = product.price + update_data.price_adjustment
                else:  # multiply
                    new_price = product.price * update_data.price_adjustment
                
                # Validate new price
                if new_price <= 0:
                    details.append({"product_id": product_id, "status": "invalid_price"})
                    continue
                
                # Update product
                product.price = new_price
                await use_case.execute(product)
                
                affected_count += 1
                details.append({
                    "product_id": product_id,
                    "status": "updated",
                    "new_price": float(new_price)
                })
                
            except Exception as e:
                details.append({"product_id": product_id, "status": "error", "error": str(e)})
        
        return BulkOperationResponse(
            message=f"Bulk price update completed. {affected_count} products updated.",
            affected_products=affected_count,
            details=details
        )
        
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error performing bulk price update"
        )


@router.patch(
    "/admin/bulk-update-stock",
    response_model=BulkOperationResponse,
    summary="Bulk Update Product Stock (Admin Only)",
    description=(
        "Actualiza stock de múltiples productos a la vez.\n\n"
        "**Tipos de ajuste**:\n"
        "- `add`: Agrega/resta stock (e.g., +50 units)\n"
        "- `set`: Establece stock a un valor fijo (e.g., set to 100)\n\n"
        "**Authentication:** Required\n"
        "**Authorization:** Admin only"
    ),
    tags=["Admin - Products"]
)
async def bulk_update_stock(
    update_data: BulkUpdateStock,
    admin_user: User = Depends(require_admin),
    use_case: UpdateProductUseCase = Depends(get_update_product_use_case)
):
    """
    Actualiza stock de múltiples productos (solo admin).
    
    Examples:
    - Add 50 units: {"product_ids": [1,2,3], "stock_adjustment": 50, "adjustment_type": "add"}
    - Remove 10: {"product_ids": [1,2,3], "stock_adjustment": -10, "adjustment_type": "add"}
    - Set to 100: {"product_ids": [1,2,3], "stock_adjustment": 100, "adjustment_type": "set"}
    """
    try:
        if update_data.adjustment_type not in ["add", "set"]:
            raise ValueError("adjustment_type must be 'add' or 'set'")
        
        affected_count = 0
        details = []
        
        for product_id in update_data.product_ids:
            try:
                # Get current product
                get_by_id_use_case = GetProductByIdUseCase(use_case.repository)
                product = await get_by_id_use_case.execute(product_id)
                
                if not product:
                    details.append({"product_id": product_id, "status": "not_found"})
                    continue
                
                # Calculate new stock
                if update_data.adjustment_type == "add":
                    new_stock = product.stock + update_data.stock_adjustment
                else:  # set
                    new_stock = update_data.stock_adjustment
                
                # Validate new stock
                if new_stock < 0:
                    details.append({"product_id": product_id, "status": "invalid_stock"})
                    continue
                
                # Update product
                product.stock = new_stock
                await use_case.execute(product)
                
                affected_count += 1
                details.append({
                    "product_id": product_id,
                    "status": "updated",
                    "new_stock": new_stock
                })
                
            except Exception as e:
                details.append({"product_id": product_id, "status": "error", "error": str(e)})
        
        return BulkOperationResponse(
            message=f"Bulk stock update completed. {affected_count} products updated.",
            affected_products=affected_count,
            details=details
        )
        
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error performing bulk stock update"
        )




