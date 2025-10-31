/**
 * CartItem Component - Item individual del carrito
 * 
 * Muestra un producto en el carrito con:
 * - Imagen
 * - Nombre y precio
 * - Controles de cantidad (+/-)
 * - Botón para remover
 * - Subtotal
 */
import { Card, InputNumber, Button, Space, Typography } from 'antd';
import { DeleteOutlined } from '@ant-design/icons';
import { useCart, CartItem as CartItemType } from '../context/CartContext';
import { formatPrice } from '@/shared/types';

const { Text } = Typography;

// ============================================
// TYPES
// ============================================

interface CartItemProps {
  item: CartItemType;  // Item del carrito
}

// ============================================
// COMPONENT
// ============================================

export const CartItem: React.FC<CartItemProps> = ({ item }) => {
  const { updateQuantity, removeItem } = useCart();
  
  // Calcular subtotal
  const subtotal = item.price * item.quantity;
  
  /**
   * Manejar cambio de cantidad
   */
  const handleQuantityChange = (value: number | null) => {
    if (value !== null && value >= 0) {
      if (value === 0) {
        // Si es 0, remover el item
        if (window.confirm('¿Remover este producto del carrito?')) {
          removeItem(item.id);
        }
      } else {
        updateQuantity(item.id, value);
      }
    }
  };
  
  /**
   * Remover item del carrito
   */
  const handleRemove = () => {
    if (window.confirm('¿Remover este producto del carrito?')) {
      removeItem(item.id);
    }
  };
  
  return (
    <Card
      size="small"
      style={{ width: '100%' }}
      bodyStyle={{ padding: 12 }}
    >
      <Space direction="vertical" style={{ width: '100%' }} size="small">
        {/* Nombre del producto */}
        <div style={{ 
          display: 'flex', 
          justifyContent: 'space-between',
          alignItems: 'flex-start'
        }}>
          <div style={{ flex: 1 }}>
            <Text strong>{item.name}</Text>
            <br />
            <Text type="secondary" style={{ fontSize: '12px' }}>
              {item.category}
            </Text>
          </div>
          
          {/* Botón remover */}
          <Button
            type="text"
            danger
            size="small"
            icon={<DeleteOutlined />}
            onClick={handleRemove}
          />
        </div>
        
        {/* Precio unitario */}
        <div>
          <Text type="secondary">Precio: </Text>
          <Text strong>${formatPrice(item.price)}</Text>
        </div>
        
        {/* Cantidad y Subtotal */}
        <div style={{ 
          display: 'flex', 
          justifyContent: 'space-between',
          alignItems: 'center'
        }}>
          {/* Control de cantidad */}
          <Space>
            <Text type="secondary">Cantidad:</Text>
            <InputNumber
              min={0}
              max={item.stock}
              value={item.quantity}
              onChange={handleQuantityChange}
              size="small"
              style={{ width: 70 }}
            />
          </Space>
          
          {/* Subtotal */}
          <div style={{ textAlign: 'right' }}>
            <Text type="secondary" style={{ fontSize: '12px' }}>Subtotal</Text>
            <br />
            <Text strong style={{ fontSize: '16px', color: '#1890ff' }}>
              ${subtotal.toFixed(2)}
            </Text>
          </div>
        </div>
        
        {/* Advertencia de stock */}
        {item.quantity > item.stock && (
          <Text type="danger" style={{ fontSize: '12px' }}>
            ⚠️ Stock insuficiente (disponible: {item.stock})
          </Text>
        )}
      </Space>
    </Card>
  );
};

