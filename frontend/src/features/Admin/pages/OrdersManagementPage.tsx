import React, { useState, useEffect } from 'react';
import { Table, Tag, Button, Space, message, Select, Typography, Card, Statistic, Row, Col } from 'antd';
import { ReloadOutlined, ClockCircleOutlined, CheckCircleOutlined, CloseCircleOutlined } from '@ant-design/icons';
import apiClient from '@/shared/services/apiClient';
import { formatPrice } from '@/shared/types';

const { Title } = Typography;
const { Option } = Select;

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

const OrdersManagementPage: React.FC = () => {
  const [orders, setOrders] = useState<Order[]>([]);
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState({
    pending: 0,
    completed: 0,
    cancelled: 0
  });

  const fetchOrders = async () => {
    setLoading(true);
    try {
      // Note: This would need an admin endpoint to get ALL orders
      // For now, using the regular orders endpoint
      const response = await apiClient.get<{ orders: Order[] }>('/orders/');
      const ordersData = response.orders || [];
      setOrders(ordersData);

      // Calculate stats
      const pending = ordersData.filter(o => o.status === 'pending').length;
      const completed = ordersData.filter(o => o.status === 'completed').length;
      const cancelled = ordersData.filter(o => o.status === 'cancelled').length;
      setStats({ pending, completed, cancelled });
    } catch (error: any) {
      message.error(error.message || 'Error al cargar órdenes');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchOrders();
  }, []);

  const handleStatusChange = async (orderId: number, newStatus: string) => {
    try {
      await apiClient.patch(`/orders/${orderId}/status`, { status: newStatus });
      message.success('Estado actualizado');
      fetchOrders();
    } catch (error: any) {
      message.error(error.message || 'Error al actualizar estado');
    }
  };

  const getStatusTag = (status: string) => {
    const config = {
      pending: { color: 'warning', icon: <ClockCircleOutlined />, text: 'Pendiente' },
      completed: { color: 'success', icon: <CheckCircleOutlined />, text: 'Completada' },
      cancelled: { color: 'error', icon: <CloseCircleOutlined />, text: 'Cancelada' }
    };
    const statusConfig = config[status as keyof typeof config] || config.pending;
    return <Tag color={statusConfig.color} icon={statusConfig.icon}>{statusConfig.text}</Tag>;
  };

  const columns = [
    {
      title: 'ID',
      dataIndex: 'id',
      key: 'id',
      width: 70,
      sorter: (a: Order, b: Order) => a.id - b.id,
    },
    {
      title: 'Usuario ID',
      dataIndex: 'user_id',
      key: 'user_id',
      width: 100,
    },
    {
      title: 'Total',
      dataIndex: 'total_amount',
      key: 'total_amount',
      render: (amount: number) => `$${amount.toFixed(2)}`,
      width: 110,
      sorter: (a: Order, b: Order) => a.total_amount - b.total_amount,
    },
    {
      title: 'Items',
      dataIndex: 'items',
      key: 'items_count',
      render: (items: OrderItem[]) => items.length,
      width: 80,
    },
    {
      title: 'Estado',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => getStatusTag(status),
      width: 130,
      filters: [
        { text: 'Pendiente', value: 'pending' },
        { text: 'Completada', value: 'completed' },
        { text: 'Cancelada', value: 'cancelled' },
      ],
      onFilter: (value: any, record: Order) => record.status === value,
    },
    {
      title: 'Fecha',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (date: string) => new Date(date).toLocaleString('es-ES'),
      width: 180,
      sorter: (a: Order, b: Order) => new Date(a.created_at).getTime() - new Date(b.created_at).getTime(),
    },
    {
      title: 'Acciones',
      key: 'actions',
      render: (_: any, record: Order) => (
        <Space>
          {record.status === 'pending' && (
            <>
              <Button
                type="link"
                size="small"
                onClick={() => handleStatusChange(record.id, 'completed')}
              >
                Completar
              </Button>
              <Button
                type="link"
                danger
                size="small"
                onClick={() => handleStatusChange(record.id, 'cancelled')}
              >
                Cancelar
              </Button>
            </>
          )}
          {record.status === 'cancelled' && (
            <Button
              type="link"
              size="small"
              onClick={() => handleStatusChange(record.id, 'pending')}
            >
              Reactivar
            </Button>
          )}
        </Space>
      ),
      width: 180,
    },
  ];

  const expandedRowRender = (record: Order) => {
    const itemsColumns = [
      {
        title: 'Producto',
        dataIndex: ['product', 'name'],
        key: 'product_name',
        render: (name: string, item: OrderItem) => name || `Producto #${item.product_id}`,
      },
      {
        title: 'Cantidad',
        dataIndex: 'quantity',
        key: 'quantity',
      },
      {
        title: 'Precio Unitario',
        dataIndex: 'price_at_purchase',
        key: 'price',
        render: (price: number) => `$${formatPrice(price)}`,
      },
      {
        title: 'Subtotal',
        key: 'subtotal',
        render: (_: any, item: OrderItem) => `$${formatPrice(item.price_at_purchase * item.quantity)}`,
      },
    ];

    return (
      <Table
        columns={itemsColumns}
        dataSource={record.items}
        pagination={false}
        rowKey="id"
        size="small"
      />
    );
  };

  return (
    <div style={{ padding: '24px' }}>
      <div style={{ marginBottom: 24, display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap' }}>
        <Title level={2} style={{ margin: 0 }}>
          Gestión de Órdenes
        </Title>
        <Button icon={<ReloadOutlined />} onClick={fetchOrders}>
          Recargar
        </Button>
      </div>

      {/* Stats Cards */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Pendientes"
              value={stats.pending}
              prefix={<ClockCircleOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Completadas"
              value={stats.completed}
              prefix={<CheckCircleOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Canceladas"
              value={stats.cancelled}
              prefix={<CloseCircleOutlined />}
              valueStyle={{ color: '#ff4d4f' }}
            />
          </Card>
        </Col>
      </Row>

      {/* Orders Table */}
      <Table
        columns={columns}
        dataSource={orders}
        rowKey="id"
        loading={loading}
        expandable={{
          expandedRowRender,
          rowExpandable: (record) => record.items.length > 0,
        }}
        scroll={{ x: 1000 }}
        pagination={{ pageSize: 10 }}
      />
    </div>
  );
};

export default OrdersManagementPage;

