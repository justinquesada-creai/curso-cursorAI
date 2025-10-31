import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { message } from 'antd';
import apiClient from '@/shared/services/apiClient';
import { User, LoginCredentials, RegisterData, AuthContextType, AuthResponse } from '../types';

// ============================================
// CONTEXT CREATION
// ============================================

const AuthContext = createContext<AuthContextType | undefined>(undefined);

// ============================================
// PROVIDER COMPONENT
// ============================================

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  // ============================================
  // INITIALIZE AUTH FROM LOCALSTORAGE
  // ============================================

  useEffect(() => {
    const initializeAuth = () => {
      try {
        const token = localStorage.getItem('access_token');
        const savedUser = localStorage.getItem('user');
        
        if (token && savedUser) {
          const parsedUser = JSON.parse(savedUser);
          setUser(parsedUser);
        }
      } catch (error) {
        console.error('Error initializing auth:', error);
        // Clear corrupted data
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
      } finally {
        setIsLoading(false);
      }
    };

    initializeAuth();
  }, []);

  // ============================================
  // LOGIN FUNCTION
  // ============================================

  const login = async (credentials: LoginCredentials) => {
    try {
      setIsLoading(true);
      
      // Call login API
      const response = await apiClient.post<AuthResponse>('/users/login', credentials);
      
      // Extract data (apiClient already returns response.data)
      const { access_token, user: userData } = response as any;
      
      if (!access_token) {
        throw new Error('No access token received');
      }
      
      // Save token
      localStorage.setItem('access_token', access_token);
      
      // If user data is included, save it
      if (userData) {
        localStorage.setItem('user', JSON.stringify(userData));
        setUser(userData);
      } else {
        // If no user data in response, fetch profile
        try {
          const profile = await apiClient.get<User>(`/users/profile/${userData?.id || 'me'}`);
          localStorage.setItem('user', JSON.stringify(profile));
          setUser(profile as User);
        } catch (profileError) {
          console.warn('Could not fetch user profile, using minimal data');
          // Use minimal user data from token
          const minimalUser: User = {
            id: 0,
            email: credentials.email,
            full_name: credentials.email,
            role: 'customer',
            is_active: true
          };
          localStorage.setItem('user', JSON.stringify(minimalUser));
          setUser(minimalUser);
        }
      }
      
      message.success('¡Login exitoso!');
    } catch (error: any) {
      message.error(error.message || 'Error al iniciar sesión');
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  // ============================================
  // REGISTER FUNCTION
  // ============================================

  const register = async (data: RegisterData) => {
    try {
      setIsLoading(true);
      
      // Call register API
      await apiClient.post('/users/register', data);
      
      message.success('¡Registro exitoso!');
      
      // Auto-login after registration
      await login({ 
        email: data.email, 
        password: data.password 
      });
    } catch (error: any) {
      message.error(error.message || 'Error al registrarse');
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  // ============================================
  // LOGOUT FUNCTION
  // ============================================

  const logout = () => {
    // Clear auth data
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
    setUser(null);
    
    message.info('Sesión cerrada');
    
    // Redirect to login
    window.location.href = '/login';
  };

  // ============================================
  // CONTEXT VALUE
  // ============================================

  const value: AuthContextType = {
    user,
    isAuthenticated: !!user,
    isLoading,
    login,
    register,
    logout,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

// ============================================
// CUSTOM HOOK
// ============================================

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  
  return context;
};

