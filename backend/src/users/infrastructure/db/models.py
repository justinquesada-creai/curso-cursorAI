"""
SQLAlchemy Models for Users

Define el modelo ORM para la persistencia de usuarios.
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from src.shared.database import Base


class UserModel(Base):
    """
    SQLAlchemy Model para la tabla users.
    
    Separado de la entidad de dominio User para mantener
    la independencia de frameworks.
    """
    __tablename__ = "users"
    
    # Primary Key
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # User Information
    email = Column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
        comment="Email del usuario (único, para login)"
    )
    
    full_name = Column(
        String(255),
        nullable=False,
        comment="Nombre completo del usuario"
    )
    
    hashed_password = Column(
        String(255),
        nullable=False,
        comment="Password hasheado con bcrypt"
    )
    
    role = Column(
        String(20),
        nullable=False,
        default="customer",
        index=True,
        comment="Rol del usuario (customer, admin)"
    )
    
    # Status
    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
        index=True,
        comment="Indica si el usuario está activo"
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
    
    def __repr__(self):
        return f"<UserModel(id={self.id}, email='{self.email}', role='{self.role}')>"

