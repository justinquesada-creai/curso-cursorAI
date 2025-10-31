"""
FastAPI Dependencies for Dependency Injection

Proporciona las dependencias necesarias para los endpoints de users.
"""
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database import get_db_session
from src.users.application.register_user import RegisterUserUseCase
from src.users.application.login_user import LoginUserUseCase
from src.users.application.get_user_profile import GetUserProfileUseCase
from src.users.executions import UsersDIContainer


# Repository dependency
async def get_user_repository(
    session: AsyncSession = Depends(get_db_session)
):
    """Dependency que proporciona el repositorio de usuarios"""
    return UsersDIContainer.get_repository(session)


# Auth Service dependency
def get_auth_service():
    """Dependency que proporciona el servicio de autenticación"""
    return UsersDIContainer.get_auth_service()


# Use Case dependencies
async def get_register_user_use_case(
    repository = Depends(get_user_repository),
    auth_service = Depends(get_auth_service)
) -> RegisterUserUseCase:
    """Dependency para RegisterUserUseCase"""
    return UsersDIContainer.get_register_user_use_case(repository, auth_service)


async def get_login_user_use_case(
    repository = Depends(get_user_repository),
    auth_service = Depends(get_auth_service)
) -> LoginUserUseCase:
    """Dependency para LoginUserUseCase"""
    return UsersDIContainer.get_login_user_use_case(repository, auth_service)


async def get_get_user_profile_use_case(
    repository = Depends(get_user_repository)
) -> GetUserProfileUseCase:
    """Dependency para GetUserProfileUseCase"""
    return UsersDIContainer.get_get_user_profile_use_case(repository)

