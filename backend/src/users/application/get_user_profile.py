"""
Get User Profile Use Case

Caso de uso para obtener el perfil de un usuario.
"""
from typing import Optional
from src.users.domain.models.user import User
from src.users.domain.interfaces.repositories import IUserRepository


class GetUserProfileUseCase:
    """
    Caso de uso: Obtener perfil de usuario.
    
    Responsabilidades:
    - Buscar usuario por ID
    - Validar que el usuario existe
    """
    
    def __init__(self, repository: IUserRepository):
        """
        Inicializa el caso de uso con sus dependencias.
        
        Args:
            repository: Repositorio de usuarios
        """
        self.repository = repository
    
    async def execute(self, user_id: int) -> Optional[User]:
        """
        Ejecuta el caso de uso de obtención de perfil.
        
        Args:
            user_id: ID del usuario
            
        Returns:
            Usuario encontrado o None
            
        Raises:
            ValueError: Si el ID no es válido
        """
        # Validar ID
        if user_id <= 0:
            raise ValueError("User ID must be greater than 0")
        
        # Obtener usuario
        user = await self.repository.get_by_id(user_id)
        
        return user

