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
  message
} from 'antd';
import { ArrowLeftOutlined, ShoppingCartOutlined } from '@ant-design/icons';
import { useProduct } from './hooks/useProducts';
import { formatPrice } from '@/shared/types';
import { useCart } from '@/features/Orders/context/CartContext';

const { Title, Paragraph } = Typography;

export const ProductDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { product, loading, error } = useProduct(Number(id));
  const { addItem } = useCart();
  
  const handleAddToCart = () => {
    if (product) {
      addItem(product, 1);
      message.success(`${product.name} agregado al carrito`);
    }
  };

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
              ${formatPrice(product.price)}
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
                onClick={handleAddToCart}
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