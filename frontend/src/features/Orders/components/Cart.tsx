/**
 * Cart Component - Carrito de compras (Drawer/Sidebar)
 * 
 * Muestra los productos en el carrito como un drawer lateral.
 * Permite ver, modificar cantidades y proceder al checkout.
 */
import { Drawer, Button, Empty, Divider, Typography, Space } from 'antd';
import { ShoppingCartOutlined, DeleteOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { CartItem as CartItemComponent } from './CartItem';

const { Title, Text } = Typography;

// ============================================
// TYPES
// ============================================

interface CartProps {
  open: boolean;              // Si el drawer está abierto
  onClose: () => void;        // Callback para cerrar
}

// ============================================
// COMPONENT
// ============================================

export const Cart: React.FC<CartProps> = ({ open, onClose }) => {
  const navigate = useNavigate();
  const { items, itemCount, total, clearCart } = useCart();
  
  /**
   * Ir al checkout y cerrar el drawer
   */
  const handleCheckout = () => {
    onClose();
    navigate('/checkout');
  };
  
  /**
   * Limpiar carrito con confirmación
   */
  const handleClearCart = () => {
    if (window.confirm('¿Estás seguro de vaciar el carrito?')) {
      clearCart();
    }
  };
  
  return (
    <Drawer
      title={
        <Space>
          <ShoppingCartOutlined />
          <span>Carrito de Compras</span>
          {itemCount > 0 && (
            <Text type="secondary">({itemCount} items)</Text>
          )}
        </Space>
      }
      placement="right"
      onClose={onClose}
      open={open}
      width={400}
      footer={
        items.length > 0 && (
          <div style={{ textAlign: 'center' }}>
            <Divider style={{ margin: '12px 0' }} />
            
            {/* Total */}
            <div style={{ 
              marginBottom: 16, 
              display: 'flex', 
              justifyContent: 'space-between',
              fontSize: '18px',
              fontWeight: 'bold'
            }}>
              <span>Total:</span>
              <span>${total.toFixed(2)}</span>
            </div>
            
            {/* Botones */}
            <Space direction="vertical" style={{ width: '100%' }}>
              <Button
                type="primary"
                size="large"
                block
                onClick={handleCheckout}
              >
                Proceder al Checkout
              </Button>
              
              <Button
                danger
                icon={<DeleteOutlined />}
                block
                onClick={handleClearCart}
              >
                Vaciar Carrito
              </Button>
            </Space>
          </div>
        )
      }
    >
      {/* Contenido del carrito */}
      {items.length === 0 ? (
        // Carrito vacío
        <Empty
          image={Empty.PRESENTED_IMAGE_SIMPLE}
          description="Tu carrito está vacío"
          style={{ marginTop: 60 }}
        >
          <Button type="primary" onClick={() => { onClose(); navigate('/products'); }}>
            Explorar Productos
          </Button>
        </Empty>
      ) : (
        // Lista de items
        <Space direction="vertical" style={{ width: '100%' }} size="middle">
          {items.map((item) => (
            <CartItemComponent key={item.id} item={item} />
          ))}
        </Space>
      )}
    </Drawer>
  );
};

