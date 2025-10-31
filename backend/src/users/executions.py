"""
Users Dependency Injection Container

Centraliza la creación y configuración de todas las dependencias del módulo users.
"""
from sqlalchemy.ext.asyncio import AsyncSession

from .domain.interfaces.repositories import IUserRepository
from .domain.interfaces.auth_service import IAuthService
from .infrastructure.db.repositories.user_repository import UserRepository
from .infrastructure.auth.jwt_service import JWTAuthService
from .application.register_user import RegisterUserUseCase
from .application.login_user import LoginUserUseCase
from .application.get_user_profile import GetUserProfileUseCase


class UsersDIContainer:
    """
    Contenedor de Dependency Injection para el módulo Users.
    
    Proporciona factory methods para crear instancias de:
    - Repositories
    - Auth Services
    - Use Cases
    """
    
    # ============================================================
    # REPOSITORY FACTORIES
    # ============================================================
    
    @staticmethod
    def get_repository(session: AsyncSession) -> IUserRepository:
        """Factory para crear el repositorio de usuarios"""
        return UserRepository(session)
    
    # ============================================================
    # SERVICE FACTORIES
    # ============================================================
    
    @staticmethod
    def get_auth_service() -> IAuthService:
        """Factory para crear el servicio de autenticación"""
        return JWTAuthService()
    
    # ============================================================
    # USE CASE FACTORIES
    # ============================================================
    
    @staticmethod
    def get_register_user_use_case(
        repository: IUserRepository,
        auth_service: IAuthService
    ) -> RegisterUserUseCase:
        """Factory para RegisterUserUseCase"""
        return RegisterUserUseCase(repository, auth_service)
    
    @staticmethod
    def get_login_user_use_case(
        repository: IUserRepository,
        auth_service: IAuthService
    ) -> LoginUserUseCase:
        """Factory para LoginUserUseCase"""
        return LoginUserUseCase(repository, auth_service)
    
    @staticmethod
    def get_get_user_profile_use_case(
        repository: IUserRepository
    ) -> GetUserProfileUseCase:
        """Factory para GetUserProfileUseCase"""
        return GetUserProfileUseCase(repository)

