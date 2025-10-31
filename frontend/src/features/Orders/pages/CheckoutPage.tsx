/**
 * Checkout Page - Página de finalización de compra
 * 
 * Permite al usuario revisar su carrito y completar la orden.
 * Muestra resumen del carrito y llama al API para crear la orden.
 */
import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Card, 
  Button, 
  Space, 
  Divider, 
  Typography, 
  List, 
  message,
  Result,
  Spin
} from 'antd';
import { ShoppingOutlined, LeftOutlined } from '@ant-design/icons';
import { useCart } from '../context/CartContext';
import apiClient from '@/shared/services/apiClient';
import { formatPrice } from '@/shared/types';

const { Title, Text } = Typography;

// ============================================
// TYPES
// ============================================

interface OrderResponse {
  id: number;
  user_id: number;
  total: number;
  status: string;
  items: Array<{
    id: number;
    product_id: number;
    product_name: string;
    quantity: number;
    price: number;
    subtotal: number;
  }>;
  created_at: string;
  updated_at?: string;
}

// ============================================
// COMPONENT
// ============================================

export const CheckoutPage: React.FC = () => {
  const navigate = useNavigate();
  const { items, total, clearCart } = useCart();
  
  const [loading, setLoading] = useState(false);
  const [orderCompleted, setOrderCompleted] = useState(false);
  const [orderId, setOrderId] = useState<number | null>(null);
  
  /**
   * Crear la orden en el backend
   */
  const handlePlaceOrder = async () => {
    setLoading(true);
    
    try {
      // Preparar datos de la orden
      const orderData = {
        items: items.map(item => ({
          product_id: item.id,
          quantity: item.quantity
        }))
      };
      
      // Llamar al API
      const orderResponse = await apiClient.post<OrderResponse>('/orders/', orderData) as unknown as OrderResponse;
      
      // Orden creada exitosamente
      message.success('¡Orden creada exitosamente!');
      
      setOrderId(orderResponse.id);
      setOrderCompleted(true);
      
      // Limpiar carrito
      clearCart();
      
    } catch (error: any) {
      console.error('Error creating order:', error);
      
      // Mostrar error específico
      const errorMessage = error.response?.data?.detail || 'Error al crear la orden';
      message.error(errorMessage);
      
    } finally {
      setLoading(false);
    }
  };
  
  // ============================================
  // RENDER: Orden completada
  // ============================================
  
  if (orderCompleted) {
    return (
      <div style={{ padding: '40px 20px', maxWidth: 800, margin: '0 auto' }}>
        <Result
          status="success"
          title="¡Orden Completada!"
          subTitle={`Tu orden #${orderId} ha sido procesada exitosamente.`}
          extra={[
            <Button 
              type="primary" 
              key="orders"
              onClick={() => navigate('/orders')}
            >
              Ver Mis Órdenes
            </Button>,
            <Button 
              key="products"
              onClick={() => navigate('/products')}
            >
              Seguir Comprando
            </Button>,
          ]}
        />
      </div>
    );
  }
  
  // ============================================
  // RENDER: Carrito vacío
  // ============================================
  
  if (items.length === 0) {
    return (
      <div style={{ padding: '40px 20px', maxWidth: 800, margin: '0 auto' }}>
        <Result
          status="warning"
          title="Tu carrito está vacío"
          subTitle="Agrega productos antes de hacer checkout"
          extra={
            <Button type="primary" onClick={() => navigate('/products')}>
              Explorar Productos
            </Button>
          }
        />
      </div>
    );
  }
  
  // ============================================
  // RENDER: Checkout normal
  // ============================================
  
  return (
    <div style={{ padding: '40px 20px', maxWidth: 800, margin: '0 auto' }}>
      <Spin spinning={loading}>
        {/* Header */}
        <Space direction="vertical" size="large" style={{ width: '100%' }}>
          <div>
            <Button 
              icon={<LeftOutlined />} 
              onClick={() => navigate('/products')}
            >
              Volver a Productos
            </Button>
            
            <Title level={2} style={{ marginTop: 16 }}>
              <ShoppingOutlined /> Checkout
            </Title>
            <Text type="secondary">
              Revisa tu orden antes de confirmar
            </Text>
          </div>
          
          {/* Resumen del carrito */}
          <Card title="Resumen de la Orden">
            <List
              dataSource={items}
              renderItem={(item) => (
                <List.Item>
                  <List.Item.Meta
                    title={item.name}
                    description={`Categoría: ${item.category}`}
                  />
                  <div style={{ textAlign: 'right' }}>
                    <div>
                      <Text type="secondary">Cantidad: </Text>
                      <Text strong>{item.quantity}</Text>
                    </div>
                    <div>
                      <Text type="secondary">Precio: </Text>
                      <Text>${formatPrice(item.price)}</Text>
                    </div>
                    <Divider style={{ margin: '8px 0' }} />
                    <div>
                      <Text strong>Subtotal: ${formatPrice((typeof item.price === 'number' ? item.price : parseFloat(item.price)) * item.quantity)}</Text>
                    </div>
                  </div>
                </List.Item>
              )}
            />
            
            {/* Total */}
            <Divider />
            <div style={{ 
              display: 'flex', 
              justifyContent: 'space-between',
              fontSize: '20px',
              fontWeight: 'bold'
            }}>
              <span>Total:</span>
              <span style={{ color: '#1890ff' }}>${formatPrice(total)}</span>
            </div>
          </Card>
          
          {/* Información adicional */}
          <Card title="Información de Envío">
            <Text type="secondary">
              📦 El envío será procesado en 2-3 días hábiles.
              <br />
              💳 Pago contra entrega.
              <br />
              📧 Recibirás un email de confirmación.
            </Text>
          </Card>
          
          {/* Botones de acción */}
          <Space style={{ width: '100%', justifyContent: 'flex-end' }}>
            <Button onClick={() => navigate('/products')}>
              Seguir Comprando
            </Button>
            <Button 
              type="primary" 
              size="large"
              onClick={handlePlaceOrder}
              disabled={loading}
            >
              Confirmar Orden
            </Button>
          </Space>
        </Space>
      </Spin>
    </div>
  );
};

export default CheckoutPage;
