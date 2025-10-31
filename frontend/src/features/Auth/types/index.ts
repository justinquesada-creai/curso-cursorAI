// ============================================
// USER TYPES
// ============================================

export interface User {
  id: number;
  email: string;
  full_name: string;
  role: 'customer' | 'admin';
  is_active: boolean;
  created_at?: string;
}

// ============================================
// AUTH REQUEST TYPES
// ============================================

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  password: string;
  full_name: string;
}

// ============================================
// AUTH RESPONSE TYPES
// ============================================

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user?: User;
}

// ============================================
// AUTH CONTEXT TYPES
// ============================================

export interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  register: (data: RegisterData) => Promise<void>;
  logout: () => void;
}

