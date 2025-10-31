# 📚 ETAPA 2: AUTHENTICATION & FEATURE-BASED FRONTEND

> **Día 2 del Proyecto E-commerce Evolution**  
> **Progreso**: 20% → 40%  
> **Duración estimada**: 2 horas

---

## 📋 TABLA DE CONTENIDOS

- [Estado Inicial del Proyecto](#estado-inicial-del-proyecto)
- [Objetivos de la Etapa](#objetivos-de-la-etapa)
- [Transformaciones Realizadas - Backend](#transformaciones-realizadas-backend)
- [Transformaciones Realizadas - Frontend](#transformaciones-realizadas-frontend)
- [Conceptos Aprendidos](#conceptos-aprendidos)
- [Estructura Final](#estructura-final)
- [Instrucciones Detalladas - TODOs Frontend](#instrucciones-detalladas-todos-frontend)
- [Verificación y Testing](#verificación-y-testing)
- [Próximos Pasos](#próximos-pasos)

---

## 🟢 ESTADO INICIAL DEL PROYECTO

### Completado en Etapa 1

**Backend:**
- ✅ Módulo Products con Clean Architecture
- ✅ 0 vulnerabilidades de SQL injection
- ✅ SQLAlchemy ORM async
- ✅ 5 endpoints REST funcionando
- ✅ Decimal para cantidades monetarias

**Frontend:**
- ⚠️ Datos hardcodeados (mockProducts)
- ⚠️ No conexión con API real
- ⚠️ Estructura monolítica
- ⚠️ No feature-based architecture

**Pendiente:**
- ❌ Sistema de usuarios
- ❌ Autenticación JWT
- ❌ Frontend conectado a backend
- ❌ Feature-based architecture

---

## 🎯 OBJETIVOS DE LA ETAPA

### Objetivo Principal (Backend - 1h)
**Crear módulo Users completo con autenticación JWT**

### Objetivo Principal (Frontend - 1h)
**Implementar feature-based architecture y conectar con backend**

### Objetivos Específicos Backend

1. ✅ **Implementar módulo Users con Clean Architecture**
   - Domain Layer: User entity con validaciones
   - Application Layer: Register, Login, GetProfile use cases
   - Infrastructure Layer: UserRepository, JWTAuthService, API endpoints

2. ✅ **Configurar autenticación JWT**
   - Password hashing con bcrypt
   - JWT token generation y validation
   - SECRET_KEY configuración

3. ✅ **Crear endpoints de autenticación**
   - POST /users/register - Registro de usuarios
   - POST /users/login - Login con JWT
   - GET /users/profile/{id} - Ver perfil

### Objetivos Específicos Frontend

1. ⏳ **Transformar a feature-based architecture**
   - Crear estructura features/
   - Separar Products en módulo independiente
   - Setup de hooks y contexts

2. ⏳ **Conectar con backend real**
   - Configurar axios client
   - Implementar API calls
   - Loading/error states

3. ⏳ **Crear componentes reutilizables**
   - ProductCard component
   - ProductsList con filtros
   - ProductDetail page

---

## 🔄 TRANSFORMACIONES REALIZADAS - BACKEND

### 1. Users Domain Layer

#### A. User Entity
**Archivo**: `backend/src/users/domain/models/user.py`

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import re

@dataclass
class User:
    """
    Entidad de dominio User.
    
    ✅ Validación de email con regex
    ✅ Normalización de email a lowercase
    ✅ Validación de roles (customer, admin)
    ✅ Password siempre hasheado, nunca en texto plano
    """
    id: Optional[int]
    email: str
    full_name: str
    hashed_password: str
    role: str = "customer"
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validaciones automáticas"""
        self._validate()
    
    def _validate(self):
        # Validar email format
        if not self._is_valid_email(self.email):
            raise ValueError("Invalid email format")
        
        # Normalizar email
        self.email = self.email.strip().lower()
        
        # Validar full_name
        if len(self.full_name.strip()) < 2:
            raise ValueError("Full name must be at least 2 characters")
        
        # Validar role
        if self.role not in ["customer", "admin"]:
            raise ValueError("Role must be customer or admin")
    
    @staticmethod
    def _is_valid_email(email: str) -> bool:
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(email_pattern, email) is not None
```

**Conceptos clave**:
- ✅ Email validation con regex
- ✅ Normalización automática (lowercase)
- ✅ Password siempre hasheado
- ✅ Roles predefinidos (customer, admin)

#### B. Interfaces del Dominio
**Archivo**: `backend/src/users/domain/interfaces/repositories.py`

```python
from abc import ABC, abstractmethod
from typing import Optional
from ..models.user import User

class IUserRepository(ABC):
    """Interface del repositorio de usuarios"""
    
    @abstractmethod
    async def get_by_id(self, user_id: int) -> Optional[User]:
        pass
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        pass
    
    @abstractmethod
    async def create(self, user: User) -> User:
        pass
    
    @abstractmethod
    async def exists_by_email(self, email: str) -> bool:
        pass
```

**Archivo**: `backend/src/users/domain/interfaces/auth_service.py`

```python
from abc import ABC, abstractmethod

class IAuthService(ABC):
    """Interface para servicios de autenticación"""
    
    @abstractmethod
    def hash_password(self, password: str) -> str:
        """Hashea password con bcrypt"""
        pass
    
    @abstractmethod
    def verify_password(self, plain: str, hashed: str) -> bool:
        """Verifica password"""
        pass
    
    @abstractmethod
    def create_access_token(
        self, user_id: int, email: str, role: str
    ) -> str:
        """Genera JWT token"""
        pass
    
    @abstractmethod
    def decode_access_token(self, token: str) -> Optional[dict]:
        """Decodifica y valida JWT"""
        pass
```

---

### 2. Users Application Layer (Use Cases)

#### A. RegisterUserUseCase
**Archivo**: `backend/src/users/application/register_user.py`

```python
class RegisterUserUseCase:
    """
    Caso de uso: Registrar nuevo usuario.
    
    Flujo:
    1. Validar que email no esté registrado
    2. Validar password (mínimo 6 caracteres)
    3. Hashear password con bcrypt
    4. Crear User entity (validaciones automáticas)
    5. Persistir en repositorio
    """
    
    def __init__(
        self,
        repository: IUserRepository,
        auth_service: IAuthService
    ):
        self.repository = repository
        self.auth_service = auth_service
    
    async def execute(
        self,
        email: str,
        password: str,
        full_name: str
    ) -> User:
        # 1. Verificar que email no exista
        if await self.repository.exists_by_email(email):
            raise ValueError(f"Email {email} is already registered")
        
        # 2. Validar password
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters")
        
        # 3. Hashear password
        hashed_password = self.auth_service.hash_password(password)
        
        # 4. Crear entidad User
        user = User(
            id=None,
            email=email,
            full_name=full_name,
            hashed_password=hashed_password,
            role="customer"
        )
        
        # 5. Persistir
        return await self.repository.create(user)
```

#### B. LoginUserUseCase
**Archivo**: `backend/src/users/application/login_user.py`

```python
class LoginUserUseCase:
    """
    Caso de uso: Login de usuario.
    
    Flujo:
    1. Buscar usuario por email
    2. Verificar que usuario esté activo
    3. Verificar password
    4. Generar JWT token
    5. Retornar (user, token)
    """
    
    async def execute(
        self,
        email: str,
        password: str
    ) -> tuple[User, str]:
        # 1. Buscar usuario
        user = await self.repository.get_by_email(email)
        if user is None:
            raise ValueError("Invalid email or password")
        
        # 2. Verificar activo
        if not user.is_active:
            raise ValueError("User account is inactive")
        
        # 3. Verificar password
        if not self.auth_service.verify_password(
            password, user.hashed_password
        ):
            raise ValueError("Invalid email or password")
        
        # 4. Generar JWT
        token = self.auth_service.create_access_token(
            user_id=user.id,
            email=user.email,
            role=user.role
        )
        
        return user, token
```

---

### 3. Users Infrastructure Layer

#### A. JWTAuthService
**Archivo**: `backend/src/users/infrastructure/auth/jwt_service.py`

```python
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class JWTAuthService(IAuthService):
    """
    Servicio de autenticación con JWT y bcrypt.
    
    Tecnologías:
    - bcrypt: Password hashing (irreversible)
    - JWT: JSON Web Tokens para autenticación stateless
    - HMAC-SHA256: Firma de tokens
    """
    
    def hash_password(self, password: str) -> str:
        """Hashea con bcrypt (cost factor 12)"""
        return pwd_context.hash(password)
    
    def verify_password(self, plain: str, hashed: str) -> bool:
        """Verifica password contra hash"""
        return pwd_context.verify(plain, hashed)
    
    def create_access_token(
        self, user_id: int, email: str, role: str
    ) -> str:
        """
        Crea JWT token con payload:
        - sub: user_id
        - email: user email
        - role: user role
        - exp: expiration time
        - iat: issued at
        """
        expire = datetime.utcnow() + timedelta(minutes=30)
        
        payload = {
            "sub": str(user_id),
            "email": email,
            "role": role,
            "exp": expire,
            "iat": datetime.utcnow()
        }
        
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
```

**Conceptos clave**:
- ✅ **bcrypt**: Password hashing con salt automático
- ✅ **JWT**: Tokens stateless con firma HMAC
- ✅ **Payload**: user_id, email, role, exp, iat
- ✅ **Expiración**: 30 minutos configurable

#### B. FastAPI Endpoints
**Archivo**: `backend/src/users/infrastructure/api/users.py`

```python
@router.post("/register", status_code=201)
async def register(
    user_data: UserRegisterSchema,
    use_case: RegisterUserUseCase = Depends(...)
):
    """
    Registrar nuevo usuario.
    
    Request body:
    {
        "email": "user@example.com",
        "password": "securepass123",
        "full_name": "John Doe"
    }
    
    Response (201):
    {
        "id": 1,
        "email": "user@example.com",
        "full_name": "John Doe",
        "role": "customer",
        "is_active": true,
        ...
    }
    """
    user = await use_case.execute(
        email=user_data.email,
        password=user_data.password,
        full_name=user_data.full_name
    )
    return UserResponseSchema.model_validate(user)


@router.post("/login")
async def login(
    credentials: UserLoginSchema,
    use_case: LoginUserUseCase = Depends(...)
):
    """
    Login de usuario.
    
    Request body:
    {
        "email": "user@example.com",
        "password": "securepass123"
    }
    
    Response:
    {
        "access_token": "eyJhbGci...",
        "token_type": "bearer",
        "user": { ... }
    }
    """
    user, token = await use_case.execute(
        email=credentials.email,
        password=credentials.password
    )
    
    return TokenResponseSchema(
        access_token=token,
        token_type="bearer",
        user=UserResponseSchema.model_validate(user)
    )
```

---

## 🎨 TRANSFORMACIONES REALIZADAS - FRONTEND

### Arquitectura Feature-Based

**ANTES** (Etapa 1):
```
frontend/src/
├── App.tsx                  # ❌ Todo mezclado
├── pages/HomePage.tsx       # ❌ Componente monolítico
└── shared/
    └── components/Header.tsx
```

**DESPUÉS** (Etapa 2):
```
frontend/src/
├── features/                # ✅ Módulos por funcionalidad
│   └── Products/
│       ├── components/      # ProductCard, ProductsList
│       ├── pages/           # ProductsPage, ProductDetailPage
│       ├── hooks/           # useProducts
│       └── types/           # Product interfaces
├── shared/
│   ├── components/          # Componentes reutilizables
│   ├── hooks/               # Hooks compartidos
│   ├── services/            # API client
│   └── types/               # Types compartidos
└── App.tsx                  # ✅ Routing limpio
```

---

## 📚 CONCEPTOS APRENDIDOS

### 1. JWT Authentication (JSON Web Tokens)

#### ¿Qué es JWT?
Un estándar abierto (RFC 7519) para crear tokens de acceso que permiten autenticación **stateless** (sin sesiones en servidor).

#### Estructura de un JWT

```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwiZW1haWwiOiJ1c2VyQGV4YW1wbGUuY29tIiwicm9sZSI6ImN1c3RvbWVyIiwiZXhwIjoxNzAwMDAwMDAwfQ.signature

[HEADER].[PAYLOAD].[SIGNATURE]
```

**Header** (base64):
```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

**Payload** (base64):
```json
{
  "sub": "1",              // Subject: user ID
  "email": "user@example.com",
  "role": "customer",
  "exp": 1700000000,       // Expiration timestamp
  "iat": 1699999700        // Issued at timestamp
}
```

**Signature** (HMAC-SHA256):
```
HMACSHA256(
  base64UrlEncode(header) + "." + base64UrlEncode(payload),
  SECRET_KEY
)
```

#### Flujo de Autenticación JWT

```
1. LOGIN:
   Client → POST /users/login {email, password}
   Server → Verify credentials
   Server → Generate JWT token
   Server → Return {access_token, user}

2. AUTHENTICATED REQUEST:
   Client → GET /orders (Authorization: Bearer eyJhbGci...)
   Server → Verify JWT signature
   Server → Check expiration
   Server → Extract user_id from payload
   Server → Process request

3. TOKEN EXPIRED:
   Client → GET /orders (token expired)
   Server → 401 Unauthorized
   Client → Redirect to /login
```

#### Ventajas de JWT
- ✅ **Stateless**: No sesiones en servidor
- ✅ **Escalable**: No shared sessions entre servidores
- ✅ **Cross-domain**: Funciona en múltiples dominios
- ✅ **Mobile-friendly**: Perfecto para apps móviles

#### Desventajas de JWT
- ❌ **No revocable fácilmente**: Token válido hasta expiración
- ❌ **Tamaño**: Más grande que session ID
- ❌ **No encriptado**: Payload es visible (no poner datos sensibles)

---

### 2. Password Hashing con bcrypt

#### ¿Por qué bcrypt?
- ✅ **Slow by design**: Dificulta ataques de fuerza bruta
- ✅ **Salt automático**: Cada hash es único
- ✅ **Cost factor ajustable**: Aumenta dificultad con el tiempo
- ✅ **Industry standard**: Usado por millones de apps

#### Ejemplo de Hash bcrypt

```python
# Password original
password = "securepass123"

# Hash bcrypt (cost factor 12)
hashed = "$2b$12$vU9FkqL.../Gx8yB2XmVGO"
         └─┬┘ └┬┘ └────────┬─────────┘
           │   │          │
        version cost    salt + hash
```

#### ❌ NUNCA hacer esto:
```python
# ❌ MD5 / SHA1 (demasiado rápidos, no salt)
hash = hashlib.md5(password.encode()).hexdigest()

# ❌ Guardar passwords en texto plano
user.password = "securepass123"

# ❌ Password reversible (encryption)
encrypted = cipher.encrypt(password)
```

#### ✅ SIEMPRE hacer esto:
```python
# ✅ bcrypt con salt automático
hashed = pwd_context.hash(password)

# ✅ Verificación segura
is_valid = pwd_context.verify(password, hashed)
```

---

### 3. Feature-Based Architecture en React

#### Principios

**Feature-Based** (✅ Recomendado):
- Organizado por **funcionalidad de negocio**
- Alta cohesión dentro de cada feature
- Bajo acoplamiento entre features
- Fácil de entender y escalar

**Component-Based tradicional** (❌ No escalable):
- Organizado por **tipo técnico**
- components/, hooks/, utils/ globales
- Difícil encontrar código relacionado
- Acoplamiento alto

#### Estructura de un Feature

```
features/Products/
├── components/              # Componentes del feature
│   ├── ProductCard.tsx
│   ├── ProductsList.tsx
│   └── ProductFilters.tsx
├── pages/                   # Páginas del feature
│   ├── ProductsPage.tsx
│   └── ProductDetailPage.tsx
├── hooks/                   # Hooks específicos
│   └── useProducts.ts
├── types/                   # Types del feature
│   └── index.ts
├── context/                 # Context (si necesario)
│   └── ProductsContext.tsx
└── utils/                   # Utilidades internas
    └── formatters.ts
```

#### Reglas de Feature-Based

1. **Self-contained**: Feature debe ser independiente
2. **Clear boundaries**: Interfaces claras entre features
3. **Shared thoughtfully**: Solo compartir lo necesario
4. **Lazy loadable**: Cada feature puede cargarse bajo demanda

---

### 4. React Hooks para API Calls

#### Custom Hook Pattern

```typescript
// useProducts.ts
export const useProducts = () => {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchProducts = async (filters?: ProductFilters) => {
    setLoading(true);
    setError(null);
    
    try {
      const data = await apiClient.get('/products', {params: filters});
      setProducts(data);
    } catch (err) {
      setError('Error loading products');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProducts();
  }, []);

  return { products, loading, error, fetchProducts };
};
```

#### Uso en Componente

```typescript
function ProductsPage() {
  const { products, loading, error, fetchProducts } = useProducts();

  if (loading) return <Spin />;
  if (error) return <Alert message={error} type="error" />;

  return (
    <ProductsList 
      products={products} 
      onRefresh={fetchProducts}
    />
  );
}
```

**Beneficios**:
- ✅ Lógica reutilizable
- ✅ Separation of concerns
- ✅ Fácil de testear
- ✅ Estados claros (loading, error, data)

---

## 📂 ESTRUCTURA FINAL

### Backend (Etapa 2 Completa)

```
backend/src/
├── products/                    # ✅ ETAPA 1
│   ├── domain/
│   ├── application/
│   ├── infrastructure/
│   └── executions.py
├── users/                       # ✅ ETAPA 2
│   ├── domain/
│   │   ├── models/
│   │   │   └── user.py          # User entity
│   │   └── interfaces/
│   │       ├── repositories.py  # IUserRepository
│   │       └── auth_service.py  # IAuthService
│   ├── application/
│   │   ├── register_user.py     # RegisterUserUseCase
│   │   ├── login_user.py        # LoginUserUseCase
│   │   └── get_user_profile.py  # GetUserProfileUseCase
│   ├── infrastructure/
│   │   ├── auth/
│   │   │   └── jwt_service.py   # JWTAuthService
│   │   ├── db/
│   │   │   ├── models.py        # UserModel (SQLAlchemy)
│   │   │   └── repositories/
│   │   │       └── user_repository.py
│   │   └── api/
│   │       ├── users.py         # Endpoints
│   │       ├── schemas.py       # Pydantic schemas
│   │       └── dependencies.py  # DI setup
│   └── executions.py            # DI Container
└── shared/
    ├── config.py                # ✅ SECRET_KEY agregado
    └── database.py              # ✅ UserModel importado
```

### Frontend (Etapa 2 - A Completar)

```
frontend/src/
├── features/                    # ⏳ A IMPLEMENTAR
│   └── Products/
│       ├── components/
│       │   ├── ProductCard.tsx
│       │   └── ProductsList.tsx
│       ├── pages/
│       │   ├── ProductsPage.tsx
│       │   └── ProductDetailPage.tsx
│       ├── hooks/
│       │   └── useProducts.ts
│       └── types/
│           └── index.ts
├── shared/
│   ├── services/
│   │   └── apiClient.ts         # ⏳ Actualizar
│   └── types/
│       └── index.ts             # ⏳ Product types
└── App.tsx                      # ⏳ Actualizar routing
```

---

## 🛠️ INSTRUCCIONES PASO A PASO - FRONTEND (Para Principiantes)

### 📋 ANTES DE EMPEZAR

#### ¿Qué vamos a hacer?
Vamos a crear la parte visual (frontend) de nuestra aplicación e-commerce que se conectará con el backend que ya funciona. Aprenderás a:
1. Conectar React con una API REST
2. Crear componentes reutilizables
3. Manejar estados de carga y errores
4. Implementar navegación entre páginas

#### Requisitos previos

**1. Backend debe estar corriendo**

Abre una terminal y ejecuta:
```bash
# Navegar a la carpeta backend
cd backend

# Activar entorno virtual (Windows)
venv\Scripts\activate

# Activar entorno virtual (Linux/Mac)
source venv/bin/activate

# Instalar dependencias nuevas
pip install -r requirements.txt

# Ejecutar setup de Stage 2 (solo primera vez)
python setup_stage2.py

# Iniciar el servidor
python main.py
```

**Verás algo como esto:**
```
🚀 Starting E-commerce Evolution API...
🔧 Initializing database...
✅ Database initialized
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**2. Verificar que el backend funciona**

Abre tu navegador y ve a: `http://localhost:8000/docs`

Deberías ver una página con documentación interactiva de la API (Swagger UI).

**3. Abrir una segunda terminal para el frontend**

No cierres la terminal del backend. Abre una **nueva terminal** para trabajar con el frontend.

---

## 📝 PASOS DETALLADOS

### PASO 1: Preparar el Proyecto Frontend

#### 1.1 Navegar a la carpeta frontend

```bash
# En la nueva terminal
cd frontend
```

#### 1.2 Verificar instalación de Node.js

```bash
node --version
npm --version
```

Deberías ver algo como:
```
v18.x.x
9.x.x
```

Si no tienes Node.js instalado, descárgalo de: https://nodejs.org/

#### 1.3 Instalar dependencias (si no lo has hecho)

```bash
npm install
```

Esto instalará todas las librerías necesarias (React, TypeScript, Ant Design, etc.)

#### 1.4 Verificar que el proyecto arranca

```bash
npm run dev
```

Deberías ver:
```
  VITE ready in XXX ms

  ➜  Local:   http://localhost:5173/
```

Abre `http://localhost:5173/` en tu navegador. Deberías ver la página actual con productos hardcodeados.

**¡Perfecto! Ahora sí empezamos a modificar código.**

Deja el servidor corriendo y abre el proyecto en tu editor de código (VS Code, etc.)

---

### PASO 2: Actualizar API Client (Conexión con Backend)

#### 2.1 ¿Qué es un API Client?

Es un archivo que configura cómo nuestra aplicación React se comunica con el backend. Usaremos **axios**, una librería para hacer peticiones HTTP.

**Analogía**: Es como configurar el "teléfono" que React usa para llamar al backend.

#### 2.2 Crear el archivo apiClient.ts

**Ubicación**: `frontend/src/shared/services/apiClient.ts`

**Paso a paso**:
1. En la carpeta `frontend/src/shared/`
2. Busca la carpeta `services/`
3. Abre el archivo `apiClient.ts`

#### 2.3 Reemplazar el contenido del archivo

**Borra TODO el contenido actual** y pega este código:

```typescript
import axios, { AxiosInstance, AxiosError } from 'axios';

// 🌐 Configuración de la URL base del backend
// Esta es la dirección donde corre nuestro servidor FastAPI
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// 📦 Crear una instancia de axios configurada
const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,        // URL base para todas las peticiones
  timeout: 10000,                // Esperar máximo 10 segundos
  headers: {
    'Content-Type': 'application/json',  // Enviar/recibir JSON
  },
});

// 🔄 Request interceptor (se ejecuta ANTES de cada petición)
apiClient.interceptors.request.use(
  (config) => {
    // Aquí podemos modificar la petición antes de enviarla
    // Por ejemplo, agregar un token de autenticación (lo haremos en Stage 4)
    
    console.log('📤 Enviando petición a:', config.url);
    return config;
  },
  (error) => {
    // Si hay un error preparando la petición
    console.error('❌ Error en la petición:', error);
    return Promise.reject(error);
  }
);

// 📨 Response interceptor (se ejecuta DESPUÉS de cada respuesta)
apiClient.interceptors.response.use(
  (response) => {
    // Si la petición fue exitosa, retornar solo los datos
    console.log('✅ Respuesta recibida de:', response.config.url);
    return response.data;
  },
  (error: AxiosError) => {
    // Si hubo un error en la respuesta
    
    if (error.response?.status === 401) {
      // Error 401: No autorizado
      console.log('🔒 No autorizado - necesitas login');
    }
    
    if (error.response?.status === 404) {
      // Error 404: No encontrado
      console.log('🔍 Recurso no encontrado');
    }
    
    if (error.response?.status === 500) {
      // Error 500: Error del servidor
      console.error('💥 Error del servidor');
    }
    
    return Promise.reject(error);
  }
);

// 🎯 Exportar el cliente para usarlo en toda la app
export default apiClient;
```

#### 2.4 Entender el código (línea por línea)

**¿Qué hace este archivo?**

1. **Importa axios**: Librería para hacer peticiones HTTP
2. **Define API_BASE_URL**: La dirección del backend (`http://localhost:8000`)
3. **Crea apiClient**: Instancia configurada de axios
4. **Request interceptor**: Se ejecuta ANTES de enviar cada petición
5. **Response interceptor**: Se ejecuta DESPUÉS de recibir cada respuesta
6. **Exporta apiClient**: Para usarlo en otros archivos

**¿Por qué interceptors?**
- Nos permiten hacer cosas automáticamente en todas las peticiones
- Por ejemplo: agregar tokens, logging, manejo de errores global

#### 2.5 Guardar y verificar

**Guarda el archivo** (Ctrl+S o Cmd+S)

**Verificar que no hay errores**:
- Mira la consola donde corre `npm run dev`
- No debería haber errores rojos
- Si hay errores de TypeScript, revisa que copiaste bien el código

✅ **PASO 2 COMPLETADO** - Ahora tenemos un cliente configurado para hablar con el backend.

---

### PASO 3: Crear Variables de Entorno

#### 3.1 ¿Qué son las variables de entorno?

Son configuraciones que cambian según el ambiente (desarrollo, producción, etc.). Por ejemplo, la URL del backend puede ser diferente en tu computadora vs en el servidor de producción.

#### 3.2 Crear archivo .env

**Ubicación**: `frontend/.env` (en la raíz de la carpeta frontend)

**Crear el archivo**:
1. En la carpeta `frontend/`
2. Crear un archivo nuevo llamado exactamente `.env` (con el punto al inicio)
3. Pegar este contenido:

```env
# URL del backend API
VITE_API_URL=http://localhost:8000
```

**Nota**: En Vite (el bundler que usa React), las variables deben empezar con `VITE_`

#### 3.3 Reiniciar el servidor de desarrollo

Para que Vite lea las nuevas variables de entorno:

1. En la terminal donde corre `npm run dev`, presiona `Ctrl+C` para detener
2. Vuelve a ejecutar: `npm run dev`

✅ **PASO 3 COMPLETADO** - Variables de entorno configuradas.

---

### PASO 4: Crear Types para Product (TypeScript)

#### 4.1 ¿Qué son los Types?

En TypeScript, los tipos definen la "forma" de nuestros datos. Es como un contrato que dice "un Product debe tener estos campos con estos tipos".

**Beneficios**:
- Autocomplete en el editor
- Errores antes de ejecutar el código
- Documentación automática

#### 4.2 Crear el archivo de types

**Ubicación**: `frontend/src/shared/types/index.ts`

**Paso a paso**:
1. En `frontend/src/shared/`
2. Crear carpeta `types/` si no existe
3. Crear archivo `index.ts` dentro de `types/`

#### 4.3 Pegar este código

```typescript
// ============================================
// 📦 PRODUCT TYPES
// ============================================

/**
 * 🛍️ Product - Representa un producto del catálogo
 * 
 * Este tipo debe coincidir con lo que retorna el backend
 * en GET /products
 */
export interface Product {
  id: number;                    // ID único del producto
  name: string;                  // Nombre del producto
  price: number;                 // Precio (en backend es Decimal)
  stock: number;                 // Cantidad disponible
  category: string;              // Categoría (Electronics, Home, etc.)
  description: string;           // Descripción del producto
  is_active: boolean;            // Si está activo o no
  created_at: string;            // Fecha de creación (ISO string)
  updated_at: string | null;     // Fecha de actualización (puede ser null)
}

/**
 * 🔍 ProductFilters - Filtros para buscar productos
 * 
 * Todos los campos son opcionales (?)
 * Se envían como query params al backend
 */
export interface ProductFilters {
  category?: string;      // Filtrar por categoría
  min_price?: number;     // Precio mínimo
  max_price?: number;     // Precio máximo
  search?: string;        // Buscar en el nombre
  skip?: number;          // Para paginación (saltar N productos)
  limit?: number;         // Límite de resultados (máximo 100)
}

/**
 * 📋 ProductListResponse - Respuesta de GET /products
 * 
 * El backend retorna este formato cuando pedimos lista de productos
 */
export interface ProductListResponse {
  products: Product[];    // Array de productos
  total: number;          // Total de productos que cumplen filtros
  skip: number;           // Cuántos productos se saltaron
  limit: number;          // Límite aplicado
}

/**
 * ➕ ProductCreateInput - Datos para crear un producto
 * 
 * Se usa en POST /products
 */
export interface ProductCreateInput {
  name: string;
  price: number;
  stock: number;
  category: string;
  description?: string;   // Opcional (?)
}

/**
 * ✏️ ProductUpdateInput - Datos para actualizar un producto
 * 
 * Se usa en PUT /products/{id}
 * Todos los campos opcionales (actualización parcial)
 */
export interface ProductUpdateInput {
  name?: string;
  price?: number;
  stock?: number;
  category?: string;
  description?: string;
  is_active?: boolean;
}

// ============================================
// 🎯 EXPORT TYPES (para usar en otros archivos)
// ============================================
```

#### 4.4 Entender las interfaces

**¿Qué es una interface?**
Define la estructura de un objeto. Por ejemplo:

```typescript
// Definimos la interfaz
interface Product {
  id: number;
  name: string;
  price: number;
}

// Usamos la interfaz
const laptop: Product = {
  id: 1,
  name: "Laptop HP",
  price: 899.99
};

// ❌ Esto daría error porque falta 'price'
const phone: Product = {
  id: 2,
  name: "iPhone"
  // Error: falta price!
};
```

**Campos opcionales con `?`**:
```typescript
interface ProductFilters {
  category?: string;  // Puede ser string o undefined
}

// Ambos son válidos:
const filter1: ProductFilters = { category: "Electronics" };
const filter2: ProductFilters = {}; // Sin category está OK
```

#### 4.5 Guardar el archivo

Guarda el archivo. TypeScript ahora "sabe" qué forma tienen nuestros productos.

✅ **PASO 4 COMPLETADO** - Types definidos.

---

### PASO 5: Crear el Hook useProducts

#### 5.1 ¿Qué es un Hook?

Un hook es una función de React que permite usar funcionalidades como:
- **useState**: Guardar datos que pueden cambiar
- **useEffect**: Ejecutar código cuando algo cambia
- **Custom hooks**: Crear nuestros propios hooks reutilizables

**useProducts** será nuestro hook personalizado para manejar productos.

#### 5.2 Crear estructura de carpetas

**Necesitamos crear**:
```
frontend/src/features/          (si no existe)
  └── Products/                 (crear)
      ├── components/           (crear)
      ├── pages/                (crear)
      ├── hooks/                (crear)
      └── types/                (crear - opcional)
```

**Cómo crear carpetas**:
1. Click derecho en `src/`
2. "Nueva carpeta" → `features`
3. Dentro de `features/`, crear `Products`
4. Dentro de `Products/`, crear: `components`, `pages`, `hooks`

#### 5.3 Crear useProducts.ts

**Ubicación**: `frontend/src/features/Products/hooks/useProducts.ts`

Crear el archivo y pegar:

### TODO 3: Crear useProducts Hook

**Archivo**: `frontend/src/features/Products/hooks/useProducts.ts`

```typescript
import { useState, useEffect, useCallback } from 'react';
import apiClient from '@/shared/services/apiClient';
import { Product, ProductFilters, ProductListResponse } from '@/shared/types';

export const useProducts = (initialFilters?: ProductFilters) => {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [filters, setFilters] = useState<ProductFilters>(initialFilters || {});

  // Fetch products from API
  const fetchProducts = useCallback(async (newFilters?: ProductFilters) => {
    setLoading(true);
    setError(null);

    try {
      const params = newFilters || filters;
      const response: ProductListResponse = await apiClient.get('/products', {
        params
      });
      
      setProducts(response.products);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Error loading products');
      console.error('Error fetching products:', err);
    } finally {
      setLoading(false);
    }
  }, [filters]);

  // Fetch on mount and when filters change
  useEffect(() => {
    fetchProducts();
  }, [fetchProducts]);

  // Update filters and refetch
  const updateFilters = (newFilters: ProductFilters) => {
    setFilters(newFilters);
    fetchProducts(newFilters);
  };

  return {
    products,
    loading,
    error,
    filters,
    fetchProducts,
    updateFilters,
  };
};

// Hook para obtener un producto por ID
export const useProduct = (productId: number) => {
  const [product, setProduct] = useState<Product | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchProduct = async () => {
      try {
        const data: Product = await apiClient.get(`/products/${productId}`);
        setProduct(data);
      } catch (err: any) {
        setError(err.response?.data?.detail || 'Error loading product');
      } finally {
        setLoading(false);
      }
    };

    fetchProduct();
  }, [productId]);

  return { product, loading, error };
};
```

---

### TODO 4: Crear ProductCard Component

**Archivo**: `frontend/src/features/Products/components/ProductCard.tsx`

```typescript
import React from 'react';
import { Card, Button, Tag, Typography } from 'antd';
import { ShoppingCartOutlined, EyeOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { Product } from '@/shared/types';

const { Meta } = Card;
const { Paragraph, Title } = Typography;

interface ProductCardProps {
  product: Product;
  onAddToCart?: (product: Product) => void;
}

export const ProductCard: React.FC<ProductCardProps> = ({
  product,
  onAddToCart,
}) => {
  const navigate = useNavigate();

  const handleViewDetails = () => {
    navigate(`/products/${product.id}`);
  };

  const handleAddToCart = () => {
    if (onAddToCart) {
      onAddToCart(product);
    }
  };

  return (
    <Card
      hoverable
      style={{ height: '100%', display: 'flex', flexDirection: 'column' }}
      cover={
        <div
          style={{
            height: 200,
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            color: 'white',
            fontSize: '48px',
            fontWeight: 'bold',
          }}
        >
          {product.name.charAt(0).toUpperCase()}
        </div>
      }
      actions={[
        <Button
          key="view"
          type="link"
          icon={<EyeOutlined />}
          onClick={handleViewDetails}
        >
          Ver Detalles
        </Button>,
        <Button
          key="cart"
          type="primary"
          icon={<ShoppingCartOutlined />}
          onClick={handleAddToCart}
          disabled={product.stock === 0}
        >
          {product.stock === 0 ? 'Sin Stock' : 'Agregar'}
        </Button>,
      ]}
    >
      <Meta
        title={
          <div>
            <div style={{ marginBottom: 8 }}>{product.name}</div>
            <Tag color="blue">{product.category}</Tag>
          </div>
        }
        description={
          <div>
            <Paragraph
              ellipsis={{ rows: 2 }}
              style={{ margin: '8px 0', color: '#666', minHeight: 44 }}
            >
              {product.description}
            </Paragraph>
            <div style={{ marginTop: 8 }}>
              <Title level={4} style={{ margin: 0, color: '#1890ff' }}>
                ${product.price.toFixed(2)}
              </Title>
              <div style={{ fontSize: '12px', color: '#999', marginTop: 4 }}>
                Stock: {product.stock} unidades
              </div>
            </div>
          </div>
        }
      />
    </Card>
  );
};
```

---

### TODO 5: Crear ProductsList Component

**Archivo**: `frontend/src/features/Products/components/ProductsList.tsx`

```typescript
import React, { useState } from 'react';
import { Row, Col, Input, Select, Button, Space, Spin, Alert } from 'antd';
import { SearchOutlined, ReloadOutlined } from '@ant-design/icons';
import { ProductCard } from './ProductCard';
import { Product, ProductFilters } from '@/shared/types';

const { Search } = Input;
const { Option } = Select;

interface ProductsListProps {
  products: Product[];
  loading: boolean;
  error: string | null;
  onFiltersChange: (filters: ProductFilters) => void;
  onRefresh: () => void;
}

export const ProductsList: React.FC<ProductsListProps> = ({
  products,
  loading,
  error,
  onFiltersChange,
  onRefresh,
}) => {
  const [search, setSearch] = useState('');
  const [category, setCategory] = useState<string | undefined>();
  const [priceRange, setPriceRange] = useState<[number?, number?]>([]);

  // Categorías únicas de los productos
  const categories = [...new Set(products.map((p) => p.category))];

  const handleSearch = (value: string) => {
    setSearch(value);
    applyFilters({ search: value || undefined });
  };

  const handleCategoryChange = (value: string) => {
    setCategory(value === 'all' ? undefined : value);
    applyFilters({ category: value === 'all' ? undefined : value });
  };

  const applyFilters = (newFilters: Partial<ProductFilters>) => {
    onFiltersChange({
      search: newFilters.search !== undefined ? newFilters.search : search || undefined,
      category: newFilters.category !== undefined ? newFilters.category : category,
      min_price: priceRange[0],
      max_price: priceRange[1],
    });
  };

  const handleClearFilters = () => {
    setSearch('');
    setCategory(undefined);
    setPriceRange([]);
    onFiltersChange({});
  };

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '50px' }}>
        <Spin size="large" />
        <p style={{ marginTop: 16 }}>Cargando productos...</p>
      </div>
    );
  }

  if (error) {
    return (
      <Alert
        message="Error"
        description={error}
        type="error"
        showIcon
        action={
          <Button size="small" onClick={onRefresh}>
            Reintentar
          </Button>
        }
      />
    );
  }

  return (
    <div>
      {/* Filtros */}
      <div style={{ marginBottom: 24, background: '#f0f2f5', padding: 16, borderRadius: 8 }}>
        <Space direction="vertical" size="middle" style={{ width: '100%' }}>
          <Row gutter={16}>
            <Col xs={24} sm={12} md={8}>
              <Search
                placeholder="Buscar productos..."
                allowClear
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                onSearch={handleSearch}
                prefix={<SearchOutlined />}
              />
            </Col>
            <Col xs={24} sm={12} md={8}>
              <Select
                style={{ width: '100%' }}
                placeholder="Seleccionar categoría"
                value={category || 'all'}
                onChange={handleCategoryChange}
              >
                <Option value="all">Todas las categorías</Option>
                {categories.map((cat) => (
                  <Option key={cat} value={cat}>
                    {cat}
                  </Option>
                ))}
              </Select>
            </Col>
            <Col xs={24} sm={24} md={8}>
              <Space>
                <Button onClick={handleClearFilters}>Limpiar</Button>
                <Button icon={<ReloadOutlined />} onClick={onRefresh}>
                  Actualizar
                </Button>
              </Space>
            </Col>
          </Row>
        </Space>
      </div>

      {/* Lista de productos */}
      {products.length === 0 ? (
        <Alert
          message="No se encontraron productos"
          description="Intenta cambiar los filtros de búsqueda."
          type="info"
          showIcon
        />
      ) : (
        <Row gutter={[24, 24]}>
          {products.map((product) => (
            <Col key={product.id} xs={24} sm={12} md={8} lg={6}>
              <ProductCard
                product={product}
                onAddToCart={(p) => console.log('Add to cart:', p)}
              />
            </Col>
          ))}
        </Row>
      )}
    </div>
  );
};
```

---

### TODO 6: Crear ProductsPage

**Archivo**: `frontend/src/features/Products/pages/ProductsPage.tsx`

```typescript
import React from 'react';
import { Typography } from 'antd';
import { ProductsList } from '../components/ProductsList';
import { useProducts } from '../hooks/useProducts';

const { Title } = Typography;

export const ProductsPage: React.FC = () => {
  const { products, loading, error, updateFilters, fetchProducts } = useProducts();

  return (
    <div style={{ padding: '24px' }}>
      <Title level={2}>Catálogo de Productos</Title>
      <p style={{ color: '#666', marginBottom: 24 }}>
        Explora nuestra selección de productos. Usa los filtros para encontrar lo que buscas.
      </p>

      <ProductsList
        products={products}
        loading={loading}
        error={error}
        onFiltersChange={updateFilters}
        onRefresh={fetchProducts}
      />
    </div>
  );
};
```

---

### TODO 7: Crear ProductDetailPage

**Archivo**: `frontend/src/features/Products/pages/ProductDetailPage.tsx`

```typescript
import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Card,
  Button,
  Tag,
  Typography,
  Row,
  Col,
  Spin,
  Alert,
  Descriptions,
} from 'antd';
import { ArrowLeftOutlined, ShoppingCartOutlined } from '@ant-design/icons';
import { useProduct } from '../hooks/useProducts';

const { Title, Paragraph } = Typography;

export const ProductDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { product, loading, error } = useProduct(Number(id));

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '100px' }}>
        <Spin size="large" />
      </div>
    );
  }

  if (error || !product) {
    return (
      <Alert
        message="Error"
        description={error || 'Producto no encontrado'}
        type="error"
        showIcon
        action={
          <Button onClick={() => navigate('/products')}>
            Volver a productos
          </Button>
        }
      />
    );
  }

  return (
    <div style={{ padding: '24px' }}>
      <Button
        icon={<ArrowLeftOutlined />}
        onClick={() => navigate('/products')}
        style={{ marginBottom: 16 }}
      >
        Volver
      </Button>

      <Row gutter={24}>
        <Col xs={24} md={10}>
          <div
            style={{
              width: '100%',
              height: 400,
              background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
              borderRadius: 8,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              color: 'white',
              fontSize: '120px',
              fontWeight: 'bold',
            }}
          >
            {product.name.charAt(0).toUpperCase()}
          </div>
        </Col>

        <Col xs={24} md={14}>
          <Card>
            <div style={{ marginBottom: 16 }}>
              <Tag color="blue">{product.category}</Tag>
              {product.stock === 0 && <Tag color="red">Sin Stock</Tag>}
            </div>

            <Title level={2}>{product.name}</Title>

            <Title level={3} style={{ color: '#1890ff', marginTop: 16 }}>
              ${product.price.toFixed(2)}
            </Title>

            <Paragraph style={{ fontSize: '16px', marginTop: 16 }}>
              {product.description}
            </Paragraph>

            <Descriptions bordered column={1} style={{ marginTop: 24 }}>
              <Descriptions.Item label="Stock Disponible">
                {product.stock} unidades
              </Descriptions.Item>
              <Descriptions.Item label="Categoría">
                {product.category}
              </Descriptions.Item>
              <Descriptions.Item label="Estado">
                {product.is_active ? 'Activo' : 'Inactivo'}
              </Descriptions.Item>
            </Descriptions>

            <div style={{ marginTop: 24 }}>
              <Button
                type="primary"
                size="large"
                icon={<ShoppingCartOutlined />}
                disabled={product.stock === 0}
                onClick={() => console.log('Add to cart:', product)}
              >
                {product.stock === 0 ? 'Producto No Disponible' : 'Agregar al Carrito'}
              </Button>
            </div>
          </Card>
        </Col>
      </Row>
    </div>
  );
};
```

---

### TODO 8: Actualizar App.tsx con Routing

**Archivo**: `frontend/src/App.tsx`

```typescript
import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { Layout } from 'antd';
import AppHeader from '@shared/components/Layout/Header';
import HomePage from './pages/HomePage';
import { ProductsPage } from './features/Products/pages/ProductsPage';
import { ProductDetailPage } from './features/Products/pages/ProductDetailPage';

const { Content, Footer } = Layout;

const App: React.FC = () => {
  return (
    <Router>
      <Layout style={{ minHeight: '100vh' }}>
        <AppHeader />

        <Content style={{ padding: '24px 50px' }}>
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/products" element={<ProductsPage />} />
            <Route path="/products/:id" element={<ProductDetailPage />} />
            
            {/* TODO Stage 3: Cart & Orders routes */}
            {/* <Route path="/cart" element={<CartPage />} /> */}
            {/* <Route path="/checkout" element={<CheckoutPage />} /> */}
            {/* <Route path="/orders" element={<OrdersPage />} /> */}
            
            {/* TODO Stage 4: Auth routes */}
            {/* <Route path="/login" element={<LoginPage />} /> */}
            {/* <Route path="/register" element={<RegisterPage />} /> */}
            {/* <Route path="/profile" element={<ProfilePage />} /> */}
            
            {/* 404 Not Found */}
            <Route path="*" element={<div>404 - Page Not Found</div>} />
          </Routes>
        </Content>

        <Footer style={{ textAlign: 'center', background: '#f0f2f5' }}>
          E-commerce Evolution ©2024 - Stage 2
        </Footer>
      </Layout>
    </Router>
  );
};

export default App;
```

---

### TODO 9: Actualizar HomePage

**Archivo**: `frontend/src/pages/HomePage.tsx`

Eliminar mockProducts y agregar link a /products:

```typescript
import React from 'react';
import { Button, Card, Col, Row, Typography } from 'antd';
import { ShoppingOutlined, RocketOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';

const { Title, Paragraph } = Typography;

const HomePage: React.FC = () => {
  const navigate = useNavigate();

  return (
    <div>
      {/* Hero Section */}
      <div
        style={{
          background: 'linear-gradient(135deg, #1890ff 0%, #096dd9 100%)',
          padding: '60px 0',
          borderRadius: '8px',
          marginBottom: '40px',
          color: 'white',
          textAlign: 'center',
        }}
      >
        <Title level={1} style={{ color: 'white', margin: 0 }}>
          Bienvenido a E-commerce Evolution
        </Title>
        <Paragraph style={{ fontSize: '18px', color: 'white', margin: '16px 0' }}>
          Proyecto educativo: De código legacy a Clean Architecture
        </Paragraph>
        <Button
          type="primary"
          size="large"
          icon={<ShoppingOutlined />}
          onClick={() => navigate('/products')}
          style={{ marginTop: 16 }}
        >
          Explorar Productos
        </Button>
      </div>

      {/* Features */}
      <Title level={2}>Características Implementadas - Stage 2</Title>
      <Row gutter={[24, 24]} style={{ marginTop: 24 }}>
        <Col xs={24} md={8}>
          <Card>
            <Title level={4}>✅ Backend - Users Module</Title>
            <ul>
              <li>Clean Architecture</li>
              <li>JWT Authentication</li>
              <li>Password hashing (bcrypt)</li>
              <li>Register, Login, Profile</li>
            </ul>
          </Card>
        </Col>
        <Col xs={24} md={8}>
          <Card>
            <Title level={4}>✅ Frontend - Feature-Based</Title>
            <ul>
              <li>Products feature completo</li>
              <li>API integration real</li>
              <li>Loading/Error states</li>
              <li>Filtros y búsqueda</li>
            </ul>
          </Card>
        </Col>
        <Col xs={24} md={8}>
          <Card>
            <Title level={4}>⏳ Próximo - Stage 3</Title>
            <ul>
              <li>Orders module</li>
              <li>Shopping Cart</li>
              <li>Checkout flow</li>
              <li>Order history</li>
            </ul>
          </Card>
        </Col>
      </Row>

      {/* Progress */}
      <div style={{ marginTop: 60, textAlign: 'center' }}>
        <Title level={3}>
          <RocketOutlined /> Progreso del Proyecto
        </Title>
        <div style={{ marginTop: 24 }}>
          <Tag color="success" style={{ padding: '8px 16px', fontSize: '14px' }}>
            Stage 1: Clean Architecture ✅
          </Tag>
          <Tag color="processing" style={{ padding: '8px 16px', fontSize: '14px' }}>
            Stage 2: Auth & Frontend 🚧
          </Tag>
          <Tag color="default" style={{ padding: '8px 16px', fontSize: '14px' }}>
            Stage 3: Orders & Cart
          </Tag>
          <Tag color="default" style={{ padding: '8px 16px', fontSize: '14px' }}>
            Stage 4: Security
          </Tag>
        </div>
      </div>
    </div>
  );
};

export default HomePage;
```

---

### TODO 10: Variables de Entorno

**Archivo**: `frontend/.env` (crear si no existe)

```env
VITE_API_URL=http://localhost:8000
```

---

## ✅ VERIFICACIÓN Y TESTING

### Backend Testing

#### 1. Verificar Users Endpoints

```bash
# Abrir Swagger
http://localhost:8000/docs

# Test Register
curl -X POST http://localhost:8000/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test123",
    "full_name": "Test User"
  }'

# Test Login
curl -X POST http://localhost:8000/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@ecommerce.com",
    "password": "admin123"
  }'

# Guardar el access_token de la respuesta

# Test Profile
curl http://localhost:8000/users/profile/1
```

### Frontend Testing

#### 1. Verificar Conexión con Backend

```bash
cd frontend
npm run dev

# Abrir navegador
http://localhost:5173

# Verificar en DevTools Console:
# - No errores de CORS
# - API calls exitosos
# - Productos cargando correctamente
```

#### 2. Checklist de Funcionalidad

- [ ] HomePage muestra hero section y link a productos
- [ ] /products lista todos los productos desde el backend
- [ ] Filtros funcionan (búsqueda, categoría)
- [ ] Click en ProductCard navega a /products/:id
- [ ] ProductDetailPage muestra información completa
- [ ] Loading states se muestran correctamente
- [ ] Error states se manejan apropiadamente
- [ ] Botón "Volver" funciona en detalle

---

## 📊 MÉTRICAS DE TRANSFORMACIÓN

### Backend (Stage 2)

| Métrica | Valor |
|---------|-------|
| Módulos creados | 2 (Products + Users) |
| Endpoints funcionando | 8 (5 products + 3 users) |
| Autenticación | ✅ JWT implementado |
| Password hashing | ✅ bcrypt |
| Clean Architecture | ✅ 100% |

### Frontend (Stage 2)

| Métrica | Antes | Después |
|---------|-------|---------|
| Arquitectura | Monolítica | Feature-based |
| Datos | Mock | API real |
| Loading states | ❌ | ✅ |
| Error handling | ❌ | ✅ |
| Componentes | 3 | 8+ |

---

## 🎓 RECURSOS DE APRENDIZAJE

### JWT & Authentication
- [JWT.io](https://jwt.io/) - Debugger y documentación
- [OWASP Authentication Cheatsheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

### React Patterns
- [React Hooks](https://react.dev/reference/react)
- [Feature-Sliced Design](https://feature-sliced.design/)

### TypeScript
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)

---

## 🚀 PRÓXIMOS PASOS: ETAPA 3

### Backend (Día 3)
- Crear módulo Orders con Clean Architecture
- Implementar validación de stock
- Transaction management
- Order status workflow

### Frontend (Día 3)
- Cart Context con Context API
- Cart sidebar/modal
- Checkout flow
- Order history page

---

## 🎉 CONGRATULACIONES

Has completado la **Etapa 2** del proyecto E-commerce Evolution.

**Progreso del proyecto**: 40% completado (2 de 5 etapas)

**Logros desbloqueados**:
- ✅ Users module con JWT authentication
- ✅ Feature-based architecture en frontend
- ✅ API integration completa
- ✅ Loading y error states profesionales

---

**Última actualización**: 2024  
**Autor**: E-commerce Evolution Project  
**Versión**: 1.0.0 - Stage 2 Complete

