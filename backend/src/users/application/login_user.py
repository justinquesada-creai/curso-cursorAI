"""
Login User Use Case

Caso de uso para autenticar un usuario y generar JWT token.
"""
from typing import Optional
from src.users.domain.models.user import User
from src.users.domain.interfaces.repositories import IUserRepository
from src.users.domain.interfaces.auth_service import IAuthService


class LoginUserUseCase:
    """
    Caso de uso: Autenticar usuario y generar JWT.
    
    Responsabilidades:
    - Buscar usuario por email
    - Verificar password
    - Generar token JWT
    - Validar que el usuario esté activo
    """
    
    def __init__(
        self,
        repository: IUserRepository,
        auth_service: IAuthService
    ):
        """
        Inicializa el caso de uso con sus dependencias.
        
        Args:
            repository: Repositorio de usuarios
            auth_service: Servicio de autenticación
        """
        self.repository = repository
        self.auth_service = auth_service
    
    async def execute(
        self,
        email: str,
        password: str
    ) -> tuple[User, str]:
        """
        Ejecuta el caso de uso de login.
        
        Args:
            email: Email del usuario
            password: Password en texto plano
            
        Returns:
            Tuple con (Usuario, JWT token)
            
        Raises:
            ValueError: Si las credenciales son inválidas o el usuario está inactivo
        """
        # 1. Buscar usuario por email
        user = await self.repository.get_by_email(email)
        
        if user is None:
            raise ValueError("Invalid email or password")
        
        # 2. Verificar que el usuario esté activo
        if not user.is_active:
            raise ValueError("User account is inactive")
        
        # 3. Verificar password
        password_valid = self.auth_service.verify_password(
            password,
            user.hashed_password
        )
        
        if not password_valid:
            raise ValueError("Invalid email or password")
        
        # 4. Generar JWT token
        access_token = self.auth_service.create_access_token(
            user_id=user.id,
            email=user.email,
            role=user.role
        )
        
        return user, access_token

