"""
Pydantic Schemas for Product API

Schemas para validación de requests y responses.
Separados de las entidades de dominio para mantener la separación de capas.
"""
from decimal import Decimal
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class ProductCreateSchema(BaseModel):
    """Schema para crear un producto"""
    name: str = Field(..., min_length=3, max_length=255, description="Nombre del producto")
    price: Decimal = Field(..., gt=0, le=Decimal("999999.99"), description="Precio del producto")
    stock: int = Field(..., ge=0, description="Cantidad en stock")
    category: str = Field(..., min_length=1, max_length=100, description="Categoría del producto")
    description: str = Field(default="", max_length=1000, description="Descripción del producto")
    
    @field_validator('name', 'category')
    @classmethod
    def strip_whitespace(cls, v: str) -> str:
        """Elimina espacios en blanco al inicio y final"""
        return v.strip()
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Laptop HP Pavilion",
                "price": 899.99,
                "stock": 10,
                "category": "Electronics",
                "description": "High performance laptop for work and entertainment"
            }
        }


class ProductUpdateSchema(BaseModel):
    """Schema para actualizar un producto (todos los campos opcionales)"""
    name: Optional[str] = Field(None, min_length=3, max_length=255)
    price: Optional[Decimal] = Field(None, gt=0, le=Decimal("999999.99"))
    stock: Optional[int] = Field(None, ge=0)
    category: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)
    is_active: Optional[bool] = None
    
    @field_validator('name', 'category')
    @classmethod
    def strip_whitespace(cls, v: Optional[str]) -> Optional[str]:
        """Elimina espacios en blanco si el valor está presente"""
        return v.strip() if v is not None else None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Laptop HP Pavilion (Updated)",
                "price": 849.99,
                "stock": 15
            }
        }


class ProductResponseSchema(BaseModel):
    """Schema para la respuesta de un producto"""
    id: int
    name: str
    price: Decimal
    stock: int
    category: str
    description: str
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True  # Permite crear desde ORM models
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Laptop HP Pavilion",
                "price": 899.99,
                "stock": 10,
                "category": "Electronics",
                "description": "High performance laptop",
                "is_active": True,
                "created_at": "2024-01-01T12:00:00",
                "updated_at": "2024-01-02T15:30:00"
            }
        }


class ProductListResponseSchema(BaseModel):
    """Schema para la respuesta de lista de productos"""
    products: list[ProductResponseSchema]
    total: int
    skip: int
    limit: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "products": [],
                "total": 0,
                "skip": 0,
                "limit": 20
            }
        }


class MessageResponseSchema(BaseModel):
    """Schema genérico para respuestas con mensajes"""
    message: str
    id: Optional[int] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Product created successfully",
                "id": 1
            }
        }






