"""
Authentication Service Interface

Define el contrato para servicios de autenticación (JWT).
"""
from abc import ABC, abstractmethod
from typing import Optional
from datetime import datetime


class IAuthService(ABC):
    """
    Interface para servicios de autenticación.
    
    Define los métodos para:
    - Hashear passwords
    - Verificar passwords
    - Crear tokens JWT
    - Verificar tokens JWT
    """
    
    @abstractmethod
    def hash_password(self, password: str) -> str:
        """
        Hashea un password en texto plano.
        
        Args:
            password: Password en texto plano
            
        Returns:
            Password hasheado
        """
        pass
    
    @abstractmethod
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """
        Verifica si un password coincide con su hash.
        
        Args:
            plain_password: Password en texto plano
            hashed_password: Password hasheado
            
        Returns:
            True si coinciden, False en caso contrario
        """
        pass
    
    @abstractmethod
    def create_access_token(
        self,
        user_id: int,
        email: str,
        role: str,
        expires_delta: Optional[int] = None
    ) -> str:
        """
        Crea un token JWT de acceso.
        
        Args:
            user_id: ID del usuario
            email: Email del usuario
            role: Rol del usuario
            expires_delta: Minutos de expiración (opcional)
            
        Returns:
            Token JWT como string
        """
        pass
    
    @abstractmethod
    def decode_access_token(self, token: str) -> Optional[dict]:
        """
        Decodifica y verifica un token JWT.
        
        Args:
            token: Token JWT a decodificar
            
        Returns:
            Payload del token si es válido, None si no es válido o está expirado
        """
        pass

