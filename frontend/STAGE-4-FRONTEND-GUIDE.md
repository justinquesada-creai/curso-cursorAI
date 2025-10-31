# 🎨 STAGE 4 - FRONTEND: Authentication & Protected Routes

## 📋 OVERVIEW

Implementar el sistema completo de autenticación en el frontend:
- Login/Register forms
- Auth Context (estado global)
- Protected Routes
- JWT token management
- Auto-redirect si no autenticado

**Tiempo estimado**: 1-2 horas

---

## 🗂️ ESTRUCTURA A CREAR

```
frontend/src/features/Auth/
├── context/
│   └── AuthContext.tsx          # 1️⃣ Estado global de auth
├── components/
│   ├── LoginForm.tsx            # 2️⃣ Formulario de login
│   ├── RegisterForm.tsx         # 3️⃣ Formulario de registro  
│   └── ProtectedRoute.tsx       # 4️⃣ HOC para rutas protegidas
├── pages/
│   ├── LoginPage.tsx            # 5️⃣ Página de login
│   ├── RegisterPage.tsx         # 6️⃣ Página de registro
│   └── ProfilePage.tsx          # 7️⃣ Página de perfil
└── types/
    └── index.ts                 # 8️⃣ Tipos de Auth
```

---

## 📝 TODOS

### Backend (✅ 100% COMPLETADO)
- [x] Auth middleware
- [x] Protected endpoints
- [x] JWT verification

### Frontend (⏳ POR HACER)
- [ ] 1. Actualizar axios con interceptors JWT
- [ ] 2. Crear tipos de Auth
- [ ] 3. Crear AuthContext
- [ ] 4. Crear LoginForm  
- [ ] 5. Crear RegisterForm
- [ ] 6. Crear ProtectedRoute
- [ ] 7. Crear LoginPage
- [ ] 8. Crear RegisterPage
- [ ] 9. Crear ProfilePage
- [ ] 10. Actualizar App.tsx con rutas

---

## 🔧 PASO 1: Actualizar API Client con JWT

**Archivo**: `frontend/src/shared/services/apiClient.ts`

**Agregar interceptors para**:
1. Agregar JWT token automáticamente a cada request
2. Manejar 401 (redirect a login)
3. Manejar refresh token (opcional)

**Código completo**:

```typescript
import axios, { AxiosInstance, AxiosError, InternalAxiosRequestConfig } from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// Crear instancia de axios
const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000,
});

// ============================================
// REQUEST INTERCEPTOR - Agregar JWT Token
// ============================================

apiClient.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    // Obtener token desde localStorage
    const token = localStorage.getItem('access_token');
    
    // Si hay token, agregarlo al header
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    
    return config;
  },
  (error: AxiosError) => {
    return Promise.reject(error);
  }
);

// ============================================
// RESPONSE INTERCEPTOR - Manejar 401
// ============================================

apiClient.interceptors.response.use(
  (response) => {
    // Si la respuesta es exitosa, retornarla directamente
    return response.data;
  },
  (error: AxiosError) => {
    // Si es 401 Unauthorized, redirect a login
    if (error.response?.status === 401) {
      // Limpiar token
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      
      // Redirect a login si no estamos ya ahí
      if (window.location.pathname !== '/login') {
        window.location.href = '/login';
      }
    }
    
    // Extraer mensaje de error
    const errorMessage = 
      (error.response?.data as any)?.detail || 
      error.message || 
      'An error occurred';
    
    return Promise.reject({ message: errorMessage, status: error.response?.status });
  }
);

export default apiClient;
```

**⚠️ IMPORTANTE**: Este código ya maneja automáticamente:
- Agregar token a todas las requests
- Redirect a login si token expirado
- Limpiar token inválido

---

## 🔧 PASO 2: Tipos de Auth

**Archivo**: `frontend/src/features/Auth/types/index.ts`

```typescript
export interface User {
  id: number;
  email: string;
  full_name: string;
  role: 'customer' | 'admin';
  is_active: boolean;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  password: string;
  full_name: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user?: User;
}

export interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  register: (data: RegisterData) => Promise<void>;
  logout: () => void;
}
```

---

## 🔧 PASO 3: AuthContext (⭐ COMPONENTE CLAVE)

**Archivo**: `frontend/src/features/Auth/context/AuthContext.tsx`

```typescript
import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { message } from 'antd';
import apiClient from '@/shared/services/apiClient';
import { User, LoginCredentials, RegisterData, AuthContextType, AuthResponse } from '../types';

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  // Inicializar auth desde localStorage
  useEffect(() => {
    const initAuth = () => {
      const token = localStorage.getItem('access_token');
      const savedUser = localStorage.getItem('user');
      
      if (token && savedUser) {
        try {
          setUser(JSON.parse(savedUser));
        } catch (error) {
          console.error('Error parsing saved user:', error);
          localStorage.removeItem('user');
          localStorage.removeItem('access_token');
        }
      }
      
      setIsLoading(false);
    };

    initAuth();
  }, []);

  // Login
  const login = async (credentials: LoginCredentials) => {
    try {
      setIsLoading(true);
      
      // Llamar API de login
      const response = await apiClient.post<AuthResponse>('/users/login', credentials);
      
      const { access_token, user: userData } = response as any;
      
      // Guardar token
      localStorage.setItem('access_token', access_token);
      
      // Obtener datos completos del usuario
      if (userData) {
        localStorage.setItem('user', JSON.stringify(userData));
        setUser(userData);
      }
      
      message.success('Login exitoso!');
    } catch (error: any) {
      message.error(error.message || 'Error al iniciar sesión');
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  // Register
  const register = async (data: RegisterData) => {
    try {
      setIsLoading(true);
      
      // Llamar API de registro
      await apiClient.post('/users/register', data);
      
      // Auto-login después de registro
      await login({ email: data.email, password: data.password });
      
      message.success('Registro exitoso! Bienvenido!');
    } catch (error: any) {
      message.error(error.message || 'Error al registrarse');
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  // Logout
  const logout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
    setUser(null);
    message.info('Sesión cerrada');
  };

  const value: AuthContextType = {
    user,
    isAuthenticated: !!user,
    isLoading,
    login,
    register,
    logout,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

// Hook personalizado para usar Auth
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};
```

---

## 🔧 PASO 4: ProtectedRoute Component

**Archivo**: `frontend/src/features/Auth/components/ProtectedRoute.tsx`

```typescript
import React from 'react';
import { Navigate } from 'react-router-dom';
import { Spin } from 'antd';
import { useAuth } from '../context/AuthContext';

interface ProtectedRouteProps {
  children: React.ReactNode;
  requireAdmin?: boolean;
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({ 
  children, 
  requireAdmin = false 
}) => {
  const { isAuthenticated, isLoading, user } = useAuth();

  // Mostrar loading mientras verifica auth
  if (isLoading) {
    return (
      <div style={{ 
        display: 'flex', 
        justifyContent: 'center', 
        alignItems: 'center', 
        height: '100vh' 
      }}>
        <Spin size="large" />
      </div>
    );
  }

  // Si no está autenticado, redirect a login
  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  // Si requiere admin pero no lo es, redirect a home
  if (requireAdmin && user?.role !== 'admin') {
    return <Navigate to="/" replace />;
  }

  // Si todo está ok, renderizar children
  return <>{children}</>;
};

export default ProtectedRoute;
```

---

## 🔧 PASO 5: LoginPage & RegisterPage

**Archivos**: `frontend/src/features/Auth/pages/LoginPage.tsx` y `RegisterPage.tsx`

Ver archivos completos en: `frontend/STAGE-4-AUTH-PAGES.md`

(Son formularios con Ant Design Form + useAuth hook)

---

## 🔧 PASO 6: Actualizar App.tsx

**Archivo**: `frontend/src/App.tsx`

```typescript
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AuthProvider } from '@/features/Auth/context/AuthContext';
import { CartProvider } from '@/features/Orders/context/CartContext';
import ProtectedRoute from '@/features/Auth/components/ProtectedRoute';

// Pages
import HomePage from '@/pages/HomePage';
import LoginPage from '@/features/Auth/pages/LoginPage';
import RegisterPage from '@/features/Auth/pages/RegisterPage';
import ProfilePage from '@/features/Auth/pages/ProfilePage';
import CheckoutPage from '@/features/Orders/pages/CheckoutPage';
import OrdersPage from '@/features/Orders/pages/OrdersPage';

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <CartProvider>
          <Routes>
            {/* Public Routes */}
            <Route path="/" element={<HomePage />} />
            <Route path="/login" element={<LoginPage />} />
            <Route path="/register" element={<RegisterPage />} />
            
            {/* Protected Routes */}
            <Route 
              path="/profile" 
              element={
                <ProtectedRoute>
                  <ProfilePage />
                </ProtectedRoute>
              } 
            />
            <Route 
              path="/checkout" 
              element={
                <ProtectedRoute>
                  <CheckoutPage />
                </ProtectedRoute>
              } 
            />
            <Route 
              path="/orders" 
              element={
                <ProtectedRoute>
                  <OrdersPage />
                </ProtectedRoute>
              } 
            />
          </Routes>
        </CartProvider>
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
```

---

## 🧪 TESTING CHECKLIST

### Funcionalidad Básica
- [ ] Register de nuevo usuario
- [ ] Login con credenciales correctas
- [ ] Error en login con credenciales incorrectas
- [ ] Logout limpia token y user
- [ ] Protected routes redirigen a login
- [ ] Token persiste después de refresh

### Token Management
- [ ] Token se agrega automáticamente a requests
- [ ] 401 limpia token y redirect a login
- [ ] User data persiste en localStorage

### UX
- [ ] Loading states funcionan
- [ ] Error messages se muestran
- [ ] Success messages se muestran
- [ ] Redirect después de login/register

---

## 🚀 PRÓXIMOS PASOS

Después de completar Stage 4 Frontend:
1. ✅ Sistema de auth completo
2. ✅ Rutas protegidas funcionando
3. 🎯 **Stage 5**: Admin Panel (FINAL!)

---

**Stage 4 Backend**: ✅ 100%  
**Stage 4 Frontend**: ⏳ Por hacer

**Tiempo estimado**: 1-2 horas

---

**¿Listo para implementar el frontend?** 🎨

