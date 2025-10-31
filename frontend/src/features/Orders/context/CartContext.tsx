/**
 * Cart Context - Estado global del carrito
 * 
 * Usa Context API de React para manejar el estado del carrito
 * compartido entre todos los componentes.
 * 
 * Funcionalidades:
 * - Agregar/remover productos
 * - Actualizar cantidades
 * - Calcular totales
 * - Persistencia en localStorage
 */
import { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { Product } from '@/shared/types';

// ============================================
// TYPES
// ============================================

/**
 * Item del carrito (extiende Product con quantity)
 */
export interface CartItem extends Product {
  quantity: number;  // Cantidad de este producto en el carrito
}

/**
 * Estado del carrito
 */
interface CartState {
  items: CartItem[];                              // Items en el carrito
  itemCount: number;                              // Total de items (suma de quantities)
  subtotal: number;                               // Subtotal sin envío
  total: number;                                  // Total final
  addItem: (product: Product, quantity?: number) => void;     // Agregar producto
  removeItem: (productId: number) => void;        // Remover producto completamente
  updateQuantity: (productId: number, quantity: number) => void;  // Actualizar cantidad
  clearCart: () => void;                          // Vaciar carrito
  isInCart: (productId: number) => boolean;       // Verificar si está en carrito
  getItemQuantity: (productId: number) => number; // Obtener cantidad de un item
}

// ============================================
// CONTEXT
// ============================================

const CartContext = createContext<CartState | undefined>(undefined);

// ============================================
// PROVIDER
// ============================================

interface CartProviderProps {
  children: ReactNode;
}

export const CartProvider: React.FC<CartProviderProps> = ({ children }) => {
  const [items, setItems] = useState<CartItem[]>([]);
  
  // ============================================
  // PERSISTENCIA EN LOCALSTORAGE
  // ============================================
  
  // Cargar items del localStorage al montar el componente
  useEffect(() => {
    const savedCart = localStorage.getItem('cart');
    if (savedCart) {
      try {
        const parsedCart = JSON.parse(savedCart);
        setItems(parsedCart);
      } catch (error) {
        console.error('Error loading cart from localStorage:', error);
      }
    }
  }, []);
  
  // Guardar items en localStorage cada vez que cambien
  useEffect(() => {
    localStorage.setItem('cart', JSON.stringify(items));
  }, [items]);
  
  // ============================================
  // CÁLCULOS
  // ============================================
  
  // Total de items (suma de cantidades)
  const itemCount = items.reduce((total, item) => total + item.quantity, 0);
  
  // Subtotal (suma de price * quantity)
  const subtotal = items.reduce((total, item) => {
    const price = typeof item.price === 'number' ? item.price : parseFloat(item.price);
    return total + (price * item.quantity);
  }, 0);
  
  // Total final (por ahora igual al subtotal, después agregar shipping/taxes)
  const total = subtotal;
  
  // ============================================
  // ACTIONS
  // ============================================
  
  /**
   * Agregar un producto al carrito
   * Si ya existe, incrementa la cantidad
   */
  const addItem = (product: Product, quantity: number = 1) => {
    setItems((currentItems) => {
      // Buscar si el producto ya está en el carrito
      const existingItemIndex = currentItems.findIndex(
        (item) => item.id === product.id
      );
      
      if (existingItemIndex > -1) {
        // Ya existe: incrementar cantidad
        const updatedItems = [...currentItems];
        updatedItems[existingItemIndex] = {
          ...updatedItems[existingItemIndex],
          quantity: updatedItems[existingItemIndex].quantity + quantity
        };
        return updatedItems;
      } else {
        // No existe: agregar nuevo item
        return [...currentItems, { ...product, quantity }];
      }
    });
  };
  
  /**
   * Remover un producto del carrito completamente
   */
  const removeItem = (productId: number) => {
    setItems((currentItems) => 
      currentItems.filter((item) => item.id !== productId)
    );
  };
  
  /**
   * Actualizar la cantidad de un producto
   * Si quantity es 0 o menor, remueve el item
   */
  const updateQuantity = (productId: number, quantity: number) => {
    if (quantity <= 0) {
      removeItem(productId);
      return;
    }
    
    setItems((currentItems) =>
      currentItems.map((item) =>
        item.id === productId
          ? { ...item, quantity }
          : item
      )
    );
  };
  
  /**
   * Vaciar el carrito completamente
   */
  const clearCart = () => {
    setItems([]);
  };
  
  /**
   * Verificar si un producto está en el carrito
   */
  const isInCart = (productId: number): boolean => {
    return items.some((item) => item.id === productId);
  };
  
  /**
   * Obtener la cantidad de un producto en el carrito
   * Retorna 0 si no está
   */
  const getItemQuantity = (productId: number): number => {
    const item = items.find((item) => item.id === productId);
    return item ? item.quantity : 0;
  };
  
  // ============================================
  // CONTEXT VALUE
  // ============================================
  
  const value: CartState = {
    items,
    itemCount,
    subtotal,
    total,
    addItem,
    removeItem,
    updateQuantity,
    clearCart,
    isInCart,
    getItemQuantity,
  };
  
  return (
    <CartContext.Provider value={value}>
      {children}
    </CartContext.Provider>
  );
};

// ============================================
// CUSTOM HOOK
// ============================================

/**
 * Hook para usar el contexto del carrito
 * 
 * Uso:
 * ```tsx
 * const { items, addItem, removeItem, total } = useCart();
 * ```
 */
export const useCart = (): CartState => {
  const context = useContext(CartContext);
  
  if (context === undefined) {
    throw new Error('useCart must be used within a CartProvider');
  }
  
  return context;
};

