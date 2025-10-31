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