"""
JWT Authentication Service

Implementación del servicio de autenticación usando JWT y bcrypt.
"""
from datetime import datetime, timedelta
from typing import Optional
from passlib.context import CryptContext
from jose import JWTError, jwt

from src.users.domain.interfaces.auth_service import IAuthService
from src.shared.config import settings


# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class JWTAuthService(IAuthService):
    """
    Servicio de autenticación con JWT y bcrypt.
    
    Implementa:
    - Password hashing con bcrypt
    - JWT token creation y validation
    """
    
    def __init__(
        self,
        secret_key: str = settings.secret_key,
        algorithm: str = settings.algorithm,
        access_token_expire_minutes: int = settings.access_token_expire_minutes
    ):
        """
        Inicializa el servicio de autenticación.
        
        Args:
            secret_key: Clave secreta para firmar JWT
            algorithm: Algoritmo de encriptación (HS256)
            access_token_expire_minutes: Minutos de expiración del token
        """
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes
    
    def hash_password(self, password: str) -> str:
        """
        Hashea un password usando bcrypt.
        
        Args:
            password: Password en texto plano
            
        Returns:
            Password hasheado con bcrypt
        """
        return pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """
        Verifica si un password coincide con su hash.
        
        Args:
            plain_password: Password en texto plano
            hashed_password: Password hasheado
            
        Returns:
            True si coinciden, False en caso contrario
        """
        return pwd_context.verify(plain_password, hashed_password)
    
    def create_access_token(
        self,
        user_id: int,
        email: str,
        role: str,
        expires_delta: Optional[int] = None
    ) -> str:
        """
        Crea un token JWT de acceso.
        
        El token incluye:
        - sub (subject): user_id
        - email: email del usuario
        - role: rol del usuario
        - exp (expiration): tiempo de expiración
        - iat (issued at): tiempo de creación
        
        Args:
            user_id: ID del usuario
            email: Email del usuario
            role: Rol del usuario (customer, admin)
            expires_delta: Minutos de expiración (opcional)
            
        Returns:
            Token JWT firmado como string
        """
        # Determinar tiempo de expiración
        if expires_delta:
            expire = datetime.utcnow() + timedelta(minutes=expires_delta)
        else:
            expire = datetime.utcnow() + timedelta(
                minutes=self.access_token_expire_minutes
            )
        
        # Payload del token
        to_encode = {
            "sub": str(user_id),  # Subject: user ID
            "email": email,
            "role": role,
            "exp": expire,  # Expiration time
            "iat": datetime.utcnow()  # Issued at
        }
        
        # Codificar y firmar el token
        encoded_jwt = jwt.encode(
            to_encode,
            self.secret_key,
            algorithm=self.algorithm
        )
        
        return encoded_jwt
    
    def decode_access_token(self, token: str) -> Optional[dict]:
        """
        Decodifica y verifica un token JWT.
        
        Verifica:
        - Firma del token
        - Tiempo de expiración
        - Formato correcto
        
        Args:
            token: Token JWT a decodificar
            
        Returns:
            Payload del token si es válido, None si no es válido o está expirado
        """
        try:
            # Decodificar y verificar el token
            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=[self.algorithm]
            )
            
            # Verificar que tenga los campos requeridos
            if "sub" not in payload or "email" not in payload:
                return None
            
            return payload
            
        except JWTError:
            # Token inválido, expirado o mal formado
            return None
        except Exception:
            # Cualquier otro error
            return None
    
    def get_user_id_from_token(self, token: str) -> Optional[int]:
        """
        Extrae el user_id de un token JWT.
        
        Args:
            token: Token JWT
            
        Returns:
            User ID si el token es válido, None en caso contrario
        """
        payload = self.decode_access_token(token)
        if payload is None:
            return None
        
        try:
            return int(payload["sub"])
        except (KeyError, ValueError):
            return None

