"""
User Repository Interface

Define el contrato para el acceso a datos de usuarios.
"""
from abc import ABC, abstractmethod
from typing import Optional
from ..models.user import User


class IUserRepository(ABC):
    """
    Interface para el repositorio de usuarios.
    
    Define los métodos que debe implementar cualquier repositorio
    de usuarios, sin importar la tecnología de persistencia.
    """
    
    @abstractmethod
    async def get_by_id(self, user_id: int) -> Optional[User]:
        """
        Obtiene un usuario por su ID.
        
        Args:
            user_id: ID del usuario
            
        Returns:
            Usuario encontrado o None
        """
        pass
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        """
        Obtiene un usuario por su email.
        
        Args:
            email: Email del usuario
            
        Returns:
            Usuario encontrado o None
        """
        pass
    
    @abstractmethod
    async def create(self, user: User) -> User:
        """
        Crea un nuevo usuario.
        
        Args:
            user: Entidad de usuario a crear
            
        Returns:
            Usuario creado con ID asignado
        """
        pass
    
    @abstractmethod
    async def update(self, user: User) -> User:
        """
        Actualiza un usuario existente.
        
        Args:
            user: Entidad de usuario con datos actualizados
            
        Returns:
            Usuario actualizado
            
        Raises:
            ValueError: Si el usuario no existe
        """
        pass
    
    @abstractmethod
    async def exists_by_email(self, email: str) -> bool:
        """
        Verifica si existe un usuario con el email dado.
        
        Args:
            email: Email a verificar
            
        Returns:
            True si existe, False en caso contrario
        """
        pass

