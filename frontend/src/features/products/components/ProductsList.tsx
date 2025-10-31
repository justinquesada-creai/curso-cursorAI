import React, { useState } from 'react';
import { Row, Col, Input, Select, Button, Space, Spin, Alert, message } from 'antd';
import { SearchOutlined, ReloadOutlined } from '@ant-design/icons';
import { ProductCard } from './ProductCard';
import { Product, ProductFilters } from '@/shared/types';
import { useCart } from '@/features/Orders/context/CartContext';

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
  const { addItem } = useCart();

  // Categorías únicas de los productos
  const categories = [...new Set(products.map((p) => p.category))];
  
  const handleAddToCart = (product: Product) => {
    addItem(product, 1);
    message.success(`${product.name} agregado al carrito`);
  };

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
                onAddToCart={handleAddToCart}
              />
            </Col>
          ))}
        </Row>
      )}
    </div>
  );
};