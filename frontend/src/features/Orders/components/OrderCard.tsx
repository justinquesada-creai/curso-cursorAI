import React from 'react';
import { Card, Tag, Typography, Space, Divider, Button } from 'antd';
import { ClockCircleOutlined, CheckCircleOutlined, CloseCircleOutlined, DollarOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { formatPrice } from '@/shared/types';

const { Text, Title } = Typography;

interface OrderItem {
  id: number;
  product_id: number;
  quantity: number;
  price_at_purchase?: number | string;  // Puede ser undefined o string
  product?: {
    id: number;
    name: string;
  };
}

interface Order {
  id: number;
  user_id: number;
  total_amount?: number | string;  // Puede ser undefined o string
  status: 'pending' | 'completed' | 'cancelled';
  created_at: string;
  items: OrderItem[];
}

interface OrderCardProps {
  order: Order;
}

const OrderCard: React.FC<OrderCardProps> = ({ order }) => {
  const navigate = useNavigate();

  const getStatusTag = (status: string) => {
    const statusConfig = {
      pending: { color: 'warning', icon: <ClockCircleOutlined />, text: 'Pendiente' },
      completed: { color: 'success', icon: <CheckCircleOutlined />, text: 'Completada' },
      cancelled: { color: 'error', icon: <CloseCircleOutlined />, text: 'Cancelada' }
    };

    const config = statusConfig[status as keyof typeof statusConfig] || statusConfig.pending;

    return (
      <Tag color={config.color} icon={config.icon}>
        {config.text}
      </Tag>
    );
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('es-ES', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  return (
    <Card
      hoverable
      style={{ marginBottom: 16 }}
      onClick={() => navigate(`/orders/${order.id}`)}
    >
      <Space direction="vertical" style={{ width: '100%' }} size="small">
        {/* Header */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Space>
            <Title level={5} style={{ margin: 0 }}>
              Orden #{order.id}
            </Title>
            {getStatusTag(order.status)}
          </Space>
          <Text type="secondary">{formatDate(order.created_at)}</Text>
        </div>

        <Divider style={{ margin: '12px 0' }} />

        {/* Items */}
        <div>
          <Text strong>Productos ({order.items.length}):</Text>
          {order.items.slice(0, 3).map((item, index) => {
            const price = item.price_at_purchase 
              ? (typeof item.price_at_purchase === 'number' ? item.price_at_purchase : parseFloat(item.price_at_purchase))
              : 0;
            return (
              <div key={index} style={{ marginTop: 8 }}>
                <Text>
                  • {item.product?.name || `Producto #${item.product_id}`} x {item.quantity} - ${formatPrice(price * item.quantity)}
                </Text>
              </div>
            );
          })}
          {order.items.length > 3 && (
            <Text type="secondary" style={{ marginTop: 8, display: 'block' }}>
              + {order.items.length - 3} productos más
            </Text>
          )}
        </div>

        <Divider style={{ margin: '12px 0' }} />

        {/* Total */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Space>
            <DollarOutlined style={{ fontSize: 20, color: '#1890ff' }} />
            <Text strong style={{ fontSize: 18 }}>
              Total: ${order.total_amount ? formatPrice(order.total_amount) : '0.00'}
            </Text>
          </Space>
          <Button type="primary" onClick={() => navigate(`/orders/${order.id}`)}>
            Ver Detalle
          </Button>
        </div>
      </Space>
    </Card>
  );
};

export default OrderCard;
