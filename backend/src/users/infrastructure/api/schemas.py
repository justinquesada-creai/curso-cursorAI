"""
Pydantic Schemas for User API

Schemas para validación de requests y responses.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, EmailStr, field_validator


class UserRegisterSchema(BaseModel):
    """Schema para registrar un usuario"""
    email: EmailStr = Field(..., description="Email del usuario")
    password: str = Field(..., min_length=6, max_length=100, description="Password (mínimo 6 caracteres)")
    full_name: str = Field(..., min_length=2, max_length=255, description="Nombre completo")
    
    @field_validator('full_name')
    @classmethod
    def strip_whitespace(cls, v: str) -> str:
        """Elimina espacios en blanco al inicio y final"""
        return v.strip()
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "securepassword123",
                "full_name": "John Doe"
            }
        }


class UserLoginSchema(BaseModel):
    """Schema para login de usuario"""
    email: EmailStr = Field(..., description="Email del usuario")
    password: str = Field(..., description="Password")
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "securepassword123"
            }
        }


class UserResponseSchema(BaseModel):
    """Schema para la respuesta de un usuario (sin password)"""
    id: int
    email: str
    full_name: str
    role: str
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "email": "user@example.com",
                "full_name": "John Doe",
                "role": "customer",
                "is_active": True,
                "created_at": "2024-01-01T12:00:00",
                "updated_at": None
            }
        }


class TokenResponseSchema(BaseModel):
    """Schema para la respuesta de autenticación con token"""
    access_token: str
    token_type: str = "bearer"
    user: UserResponseSchema
    
    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "user": {
                    "id": 1,
                    "email": "user@example.com",
                    "full_name": "John Doe",
                    "role": "customer",
                    "is_active": True,
                    "created_at": "2024-01-01T12:00:00",
                    "updated_at": None
                }
            }
        }


class MessageResponseSchema(BaseModel):
    """Schema genérico para respuestas con mensajes"""
    message: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "User registered successfully"
            }
        }

