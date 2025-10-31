"""
Authentication Middleware

Dependency para verificar JWT tokens y obtener el usuario actual.
"""
from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError

from src.users.infrastructure.auth.jwt_service import JWTAuthService
from src.users.domain.models.user import User
from src.users.domain.interfaces.repositories import IUserRepository
from src.users.executions import UsersDIContainer
from src.shared.database import get_db_session
from sqlalchemy.ext.asyncio import AsyncSession


# ============================================
# SECURITY SCHEME
# ============================================

# Bearer token security scheme
security = HTTPBearer()


# ============================================
# AUTH SERVICE
# ============================================

def get_auth_service() -> JWTAuthService:
    """
    Obtiene una instancia del servicio de autenticación.
    
    Returns:
        JWTAuthService instance
    """
    return JWTAuthService()


async def get_user_repository(
    session: AsyncSession = Depends(get_db_session)
) -> IUserRepository:
    """
    Obtiene el repositorio de usuarios.
    
    Args:
        session: Database session
        
    Returns:
        IUserRepository instance
    """
    return UsersDIContainer.get_repository(session)


# ============================================
# AUTHENTICATION DEPENDENCIES
# ============================================

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    auth_service: JWTAuthService = Depends(get_auth_service),
    user_repository: IUserRepository = Depends(get_user_repository)
) -> User:
    """
    Dependency para obtener el usuario actual desde el JWT token.
    
    Verifica el token JWT y retorna el usuario autenticado.
    
    Args:
        credentials: Bearer token credentials
        auth_service: Servicio de autenticación
        user_repository: Repositorio de usuarios
        
    Returns:
        Usuario autenticado
        
    Raises:
        HTTPException 401: Si el token es inválido o el usuario no existe
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Extraer el token
        token = credentials.credentials
        
        # Decodificar el token
        payload = auth_service.decode_access_token(token)
        
        if payload is None:
            raise credentials_exception
        
        # Obtener el user_id del payload
        user_id: Optional[int] = payload.get("sub")
        
        if user_id is None:
            raise credentials_exception
        
        # Buscar el usuario en la BD
        user = await user_repository.get_by_id(int(user_id))
        
        if user is None:
            raise credentials_exception
        
        # Verificar que el usuario esté activo
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Inactive user"
            )
        
        return user
        
    except JWTError:
        raise credentials_exception
    except Exception as e:
        print(f"Error in get_current_user: {e}")
        raise credentials_exception


async def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Dependency para obtener el usuario actual y verificar que está activo.
    
    Args:
        current_user: Usuario autenticado
        
    Returns:
        Usuario activo
        
    Raises:
        HTTPException 400: Si el usuario está inactivo
    """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )
    return current_user


# ============================================
# ROLE-BASED ACCESS CONTROL
# ============================================

def require_role(required_role: str):
    """
    Dependency factory para verificar que el usuario tiene el rol requerido.
    
    Usage:
        @router.get("/admin-only", dependencies=[Depends(require_role("admin"))])
        async def admin_endpoint():
            ...
    
    Args:
        required_role: Rol requerido ("admin", "customer", etc.)
        
    Returns:
        Dependency function
    """
    async def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Required role: {required_role}"
            )
        return current_user
    
    return role_checker


async def require_admin(current_user: User = Depends(get_current_user)) -> User:
    """
    Dependency para verificar que el usuario es admin.
    
    Args:
        current_user: Usuario autenticado
        
    Returns:
        Usuario admin
        
    Raises:
        HTTPException 403: Si el usuario no es admin
    """
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user


# ============================================
# OPTIONAL AUTHENTICATION
# ============================================

async def get_current_user_optional(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    auth_service: JWTAuthService = Depends(get_auth_service),
    user_repository: IUserRepository = Depends(get_user_repository)
) -> Optional[User]:
    """
    Dependency para obtener el usuario actual, pero sin requerir autenticación.
    
    Útil para endpoints que funcionan tanto con usuario autenticado como sin él.
    
    Args:
        credentials: Bearer token credentials (opcional)
        auth_service: Servicio de autenticación
        user_repository: Repositorio de usuarios
        
    Returns:
        Usuario autenticado o None
    """
    if credentials is None:
        return None
    
    try:
        return await get_current_user(credentials, auth_service, user_repository)
    except HTTPException:
        return None

