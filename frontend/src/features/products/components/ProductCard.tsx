import React from 'react';
import { Card, Button, Tag, Typography } from 'antd';
import { ShoppingCartOutlined, EyeOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { Product, formatPrice } from '@/shared/types';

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
                ${formatPrice(product.price)}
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