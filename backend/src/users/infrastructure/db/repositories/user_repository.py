"""
User Repository Implementation with SQLAlchemy

Implementación concreta del repositorio de usuarios.
"""
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.users.domain.models.user import User
from src.users.domain.interfaces.repositories import IUserRepository
from src.users.infrastructure.db.models import UserModel


class UserRepository(IUserRepository):
    """
    Implementación del repositorio de usuarios con SQLAlchemy.
    
    Todas las queries son seguras (ORM, no SQL injection).
    """
    
    def __init__(self, session: AsyncSession):
        """
        Inicializa el repositorio con una sesión de SQLAlchemy.
        
        Args:
            session: Sesión asíncrona de SQLAlchemy
        """
        self.session = session
    
    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Obtiene un usuario por su ID"""
        query = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(query)
        db_user = result.scalar_one_or_none()
        
        if db_user is None:
            return None
        
        return self._to_domain(db_user)
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """Obtiene un usuario por su email"""
        # Normalizar email a lowercase
        email = email.lower().strip()
        
        query = select(UserModel).where(UserModel.email == email)
        result = await self.session.execute(query)
        db_user = result.scalar_one_or_none()
        
        if db_user is None:
            return None
        
        return self._to_domain(db_user)
    
    async def create(self, user: User) -> User:
        """Crea un nuevo usuario"""
        db_user = UserModel(
            email=user.email,
            full_name=user.full_name,
            hashed_password=user.hashed_password,
            role=user.role,
            is_active=user.is_active
        )
        
        self.session.add(db_user)
        await self.session.flush()
        await self.session.refresh(db_user)
        
        return self._to_domain(db_user)
    
    async def update(self, user: User) -> User:
        """Actualiza un usuario existente"""
        query = select(UserModel).where(UserModel.id == user.id)
        result = await self.session.execute(query)
        db_user = result.scalar_one_or_none()
        
        if db_user is None:
            raise ValueError(f"User with ID {user.id} not found")
        
        # Actualizar campos
        db_user.email = user.email
        db_user.full_name = user.full_name
        db_user.hashed_password = user.hashed_password
        db_user.role = user.role
        db_user.is_active = user.is_active
        
        await self.session.flush()
        await self.session.refresh(db_user)
        
        return self._to_domain(db_user)
    
    async def exists_by_email(self, email: str) -> bool:
        """Verifica si existe un usuario con el email dado"""
        email = email.lower().strip()
        
        query = select(UserModel.id).where(UserModel.email == email)
        result = await self.session.execute(query)
        user_id = result.scalar_one_or_none()
        
        return user_id is not None
    
    def _to_domain(self, db_user: UserModel) -> User:
        """
        Mapea un modelo SQLAlchemy a una entidad de dominio.
        
        Args:
            db_user: Modelo SQLAlchemy
            
        Returns:
            Entidad de dominio User
        """
        return User(
            id=db_user.id,
            email=db_user.email,
            full_name=db_user.full_name,
            hashed_password=db_user.hashed_password,
            role=db_user.role,
            is_active=db_user.is_active,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )

