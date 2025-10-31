import React from 'react';
import { Typography } from 'antd';
import { ProductsList } from '../../components/ProductsList';
import { useProducts } from './hooks/useProducts';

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