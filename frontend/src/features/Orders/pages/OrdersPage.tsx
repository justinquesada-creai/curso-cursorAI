import React, { useState, useEffect } from 'react';
import { Typography, Spin, Empty, message, Space, Button } from 'antd';
import { ShoppingOutlined, ReloadOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import OrderCard from '../components/OrderCard';
import apiClient from '@/shared/services/apiClient';

const { Title, Text } = Typography;

interface OrderItem {
  id: number;
  product_id: number;
  quantity: number;
  price_at_purchase: number;
  product?: {
    id: number;
    name: string;
  };
}

interface Order {
  id: number;
  user_id: number;
  total_amount: number;
  status: 'pending' | 'completed' | 'cancelled';
  created_at: string;
  items: OrderItem[];
}

const OrdersPage: React.FC = () => {
  const [orders, setOrders] = useState<Order[]>([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  const fetchOrders = async () => {
    setLoading(true);
    try {
      const response = await apiClient.get<{ orders: Order[] }>('/orders/');
      setOrders(response.orders || []);
    } catch (error: any) {
      console.error('Error fetching orders:', error);
      message.error(error.message || 'Error al cargar las órdenes');
      
      // Si error de auth, el interceptor ya redirigió a /login
      if (error.status !== 401) {
        message.error('No se pudieron cargar las órdenes. Intenta de nuevo.');
      }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchOrders();
  }, []);

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '100px 20px' }}>
        <Spin size="large" tip="Cargando tus órdenes..." />
      </div>
    );
  }

  return (
    <div style={{ maxWidth: 1200, margin: '0 auto', padding: '24px' }}>
      {/* Header */}
      <Space direction="vertical" size="large" style={{ width: '100%' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap' }}>
          <div>
            <Title level={2}>
              <ShoppingOutlined /> Mis Órdenes
            </Title>
            <Text type="secondary">
              Historial de todas tus compras
            </Text>
          </div>
          <Space>
            <Button icon={<ReloadOutlined />} onClick={fetchOrders}>
              Actualizar
            </Button>
            <Button type="primary" onClick={() => navigate('/products')}>
              Seguir Comprando
            </Button>
          </Space>
        </div>

        {/* Orders List */}
        {orders.length === 0 ? (
          <Empty
            image={Empty.PRESENTED_IMAGE_SIMPLE}
            description={
              <span>
                No tienes órdenes aún.
                <br />
                <Button type="primary" onClick={() => navigate('/products')} style={{ marginTop: 16 }}>
                  Ir a Productos
                </Button>
              </span>
            }
          />
        ) : (
          <div>
            <Text type="secondary" style={{ marginBottom: 16, display: 'block' }}>
              Total: {orders.length} {orders.length === 1 ? 'orden' : 'órdenes'}
            </Text>
            {orders.map(order => (
              <OrderCard key={order.id} order={order} />
            ))}
          </div>
        )}
      </Space>
    </div>
  );
};

export default OrdersPage;
