"""
User Domain Entity

Entidad de dominio que representa un usuario en el sistema.
Contiene las reglas de negocio y validaciones.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import re


@dataclass
class User:
    """
    Entidad de dominio User.
    
    Representa un usuario del sistema con sus propiedades
    y validaciones de negocio encapsuladas.
    
    Attributes:
        id: Identificador único del usuario
        email: Email del usuario (único, usado para login)
        full_name: Nombre completo del usuario
        hashed_password: Password hasheado (nunca en texto plano)
        role: Rol del usuario (customer, admin)
        is_active: Indica si el usuario está activo
        created_at: Fecha de creación
        updated_at: Fecha de última actualización
    """
    id: Optional[int]
    email: str
    full_name: str
    hashed_password: str
    role: str = "customer"
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validaciones de dominio ejecutadas automáticamente"""
        self._validate()
    
    def _validate(self):
        """Ejecuta todas las validaciones de negocio"""
        # Validar email
        if not self.email or not self.email.strip():
            raise ValueError("Email is required")
        
        email = self.email.strip().lower()
        if not self._is_valid_email(email):
            raise ValueError("Invalid email format")
        
        self.email = email  # Normalizar a lowercase
        
        # Validar full_name
        if not self.full_name or not self.full_name.strip():
            raise ValueError("Full name is required")
        
        if len(self.full_name.strip()) < 2:
            raise ValueError("Full name must be at least 2 characters long")
        
        if len(self.full_name) > 255:
            raise ValueError("Full name cannot exceed 255 characters")
        
        # Validar hashed_password
        if not self.hashed_password:
            raise ValueError("Hashed password is required")
        
        # Validar role
        valid_roles = ["customer", "admin"]
        if self.role not in valid_roles:
            raise ValueError(f"Role must be one of: {', '.join(valid_roles)}")
    
    @staticmethod
    def _is_valid_email(email: str) -> bool:
        """
        Valida formato de email usando regex.
        
        Args:
            email: Email a validar
            
        Returns:
            True si el formato es válido
        """
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(email_pattern, email) is not None
    
    def is_admin(self) -> bool:
        """Verifica si el usuario es administrador"""
        return self.role == "admin"
    
    def is_customer(self) -> bool:
        """Verifica si el usuario es cliente"""
        return self.role == "customer"
    
    def activate(self) -> None:
        """Activa el usuario"""
        self.is_active = True
    
    def deactivate(self) -> None:
        """Desactiva el usuario"""
        self.is_active = False
    
    def to_dict_safe(self) -> dict:
        """
        Convierte el usuario a dict sin información sensible.
        
        NO incluye hashed_password.
        
        Returns:
            Dict con información pública del usuario
        """
        return {
            "id": self.id,
            "email": self.email,
            "full_name": self.full_name,
            "role": self.role,
            "is_active": self.is_active,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

