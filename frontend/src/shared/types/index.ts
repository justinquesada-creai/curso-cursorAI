
export interface Product {
  id: number;                    // ID único del producto
  name: string;                  // Nombre del producto
  price: number | string;        // Precio (puede venir como string desde backend)
  stock: number;                 // Cantidad disponible
  category: string;              // Categoría (Electronics, Home, etc.)
  description: string;           // Descripción del producto
  is_active: boolean;            // Si está activo o no
  created_at: string;            // Fecha de creación (ISO string)
  updated_at: string | null;     // Fecha de actualización (puede ser null)
}

/**
 * Convierte un precio a número de forma segura
 */
export function formatPrice(price: number | string): string {
  const numPrice = typeof price === 'number' ? price : parseFloat(price);
  return numPrice.toFixed(2);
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