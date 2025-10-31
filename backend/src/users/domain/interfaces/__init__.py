"""User domain interfaces"""
from .repositories import IUserRepository
from .auth_service import IAuthService

__all__ = ["IUserRepository", "IAuthService"]

