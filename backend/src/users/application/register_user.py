"""
Register User Use Case

Caso de uso para registrar un nuevo usuario en el sistema.
"""
from src.users.domain.models.user import User
from src.users.domain.interfaces.repositories import IUserRepository
from src.users.domain.interfaces.auth_service import IAuthService


class RegisterUserUseCase:
    """
    Caso de uso: Registrar un nuevo usuario.
    
    Responsabilidades:
    - Validar que el email no esté registrado
    - Hashear el password
    - Crear entidad User
    - Persistir en el repositorio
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
        password: str,
        full_name: str,
        role: str = "customer"
    ) -> User:
        """
        Ejecuta el caso de uso de registro de usuario.
        
        Args:
            email: Email del usuario
            password: Password en texto plano
            full_name: Nombre completo
            role: Rol del usuario (customer por defecto)
            
        Returns:
            Usuario creado (sin password en respuesta)
            
        Raises:
            ValueError: Si el email ya está registrado o datos inválidos
        """
        # 1. Validar que el email no esté registrado
        email_exists = await self.repository.exists_by_email(email)
        if email_exists:
            raise ValueError(f"Email {email} is already registered")
        
        # 2. Validar password
        if not password or len(password) < 6:
            raise ValueError("Password must be at least 6 characters long")
        
        if len(password) > 100:
            raise ValueError("Password cannot exceed 100 characters")
        
        # 3. Hashear el password
        hashed_password = self.auth_service.hash_password(password)
        
        # 4. Crear entidad de dominio (validaciones automáticas)
        user = User(
            id=None,
            email=email.strip().lower(),
            full_name=full_name.strip(),
            hashed_password=hashed_password,
            role=role,
            is_active=True
        )
        
        # 5. Persistir usuario
        created_user = await self.repository.create(user)
        
        return created_user

