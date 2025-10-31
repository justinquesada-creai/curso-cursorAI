import React, { useState, useEffect } from 'react';
import { Card, Row, Col, Statistic, Typography, Spin, message, Tag, Table, Space } from 'antd';
import { 
  DollarOutlined, 
  ShoppingOutlined, 
  AppstoreOutlined, 
  TeamOutlined,
  ClockCircleOutlined,
  CheckCircleOutlined,
  CloseCircleOutlined,
  ReloadOutlined
} from '@ant-design/icons';
import apiClient from '@/shared/services/apiClient';
import { useNavigate } from 'react-router-dom';

const { Title, Text } = Typography;

interface DashboardStats {
  total_revenue: number;
  total_orders: number;
  total_products: number;
  total_users: number;
  pending_orders: number;
  completed_orders: number;
  cancelled_orders: number;
  products_in_stock: number;
  products_out_of_stock: number;
  active_users: number;
  inactive_users: number;
  admin_users: number;
  customer_users: number;
  recent_orders: Array<{
    id: number;
    user_id: number;
    user_email: string;
    total_amount: number;
    status: string;
    created_at: string;
    items_count: number;
  }>;
}

const DashboardPage: React.FC = () => {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  const fetchStats = async () => {
    setLoading(true);
    try {
      const data = await apiClient.get<DashboardStats>('/dashboard/stats');
      setStats(data as DashboardStats);
    } catch (error: any) {
      message.error(error.message || 'Error al cargar estadísticas');
      console.error('Error fetching stats:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchStats();
  }, []);

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '100px' }}>
        <Spin size="large" tip="Cargando dashboard..." />
      </div>
    );
  }

  if (!stats) {
    return (
      <div style={{ textAlign: 'center', padding: '100px' }}>
        <Text type="danger">Error al cargar estadísticas</Text>
      </div>
    );
  }

  const getStatusTag = (status: string) => {
    const config = {
      pending: { color: 'warning', icon: <ClockCircleOutlined />, text: 'Pendiente' },
      completed: { color: 'success', icon: <CheckCircleOutlined />, text: 'Completada' },
      cancelled: { color: 'error', icon: <CloseCircleOutlined />, text: 'Cancelada' }
    };
    const statusConfig = config[status as keyof typeof config] || config.pending;
    return <Tag color={statusConfig.color} icon={statusConfig.icon}>{statusConfig.text}</Tag>;
  };

  const ordersColumns = [
    {
      title: 'ID',
      dataIndex: 'id',
      key: 'id',
      width: 70,
    },
    {
      title: 'Usuario',
      dataIndex: 'user_email',
      key: 'user_email',
    },
    {
      title: 'Total',
      dataIndex: 'total_amount',
      key: 'total_amount',
      render: (amount: number) => `$${amount.toFixed(2)}`,
      width: 100,
    },
    {
      title: 'Items',
      dataIndex: 'items_count',
      key: 'items_count',
      width: 80,
    },
    {
      title: 'Estado',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => getStatusTag(status),
      width: 130,
    },
    {
      title: 'Fecha',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (date: string) => new Date(date).toLocaleDateString('es-ES'),
      width: 110,
    },
  ];

  return (
    <div style={{ padding: '24px' }}>
      {/* Header */}
      <div style={{ marginBottom: 24, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <Title level={2} style={{ margin: 0 }}>
            Dashboard Administrativo
          </Title>
          <Text type="secondary">Vista general del negocio</Text>
        </div>
        <Space>
          <ReloadOutlined 
            style={{ fontSize: 20, cursor: 'pointer' }} 
            onClick={fetchStats} 
          />
        </Space>
      </div>

      {/* Main Metrics */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="Revenue Total"
              value={stats.total_revenue}
              precision={2}
              prefix={<DollarOutlined />}
              valueStyle={{ color: '#3f8600' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable onClick={() => navigate('/admin/orders')}>
            <Statistic
              title="Total Órdenes"
              value={stats.total_orders}
              prefix={<ShoppingOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable onClick={() => navigate('/admin/products')}>
            <Statistic
              title="Total Productos"
              value={stats.total_products}
              prefix={<AppstoreOutlined />}
              valueStyle={{ color: '#722ed1' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="Total Usuarios"
              value={stats.total_users}
              prefix={<TeamOutlined />}
              valueStyle={{ color: '#eb2f96' }}
            />
          </Card>
        </Col>
      </Row>

      {/* Orders Breakdown */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} md={8}>
          <Card>
            <Statistic
              title="Órdenes Pendientes"
              value={stats.pending_orders}
              prefix={<ClockCircleOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} md={8}>
          <Card>
            <Statistic
              title="Órdenes Completadas"
              value={stats.completed_orders}
              prefix={<CheckCircleOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col xs={24} md={8}>
          <Card>
            <Statistic
              title="Órdenes Canceladas"
              value={stats.cancelled_orders}
              prefix={<CloseCircleOutlined />}
              valueStyle={{ color: '#ff4d4f' }}
            />
          </Card>
        </Col>
      </Row>

      {/* Products & Users Stats */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} md={12}>
          <Card title="Estado de Productos">
            <Row gutter={16}>
              <Col span={12}>
                <Statistic
                  title="En Stock"
                  value={stats.products_in_stock}
                  valueStyle={{ color: '#52c41a', fontSize: 24 }}
                />
              </Col>
              <Col span={12}>
                <Statistic
                  title="Agotados"
                  value={stats.products_out_of_stock}
                  valueStyle={{ color: '#ff4d4f', fontSize: 24 }}
                />
              </Col>
            </Row>
          </Card>
        </Col>
        <Col xs={24} md={12}>
          <Card title="Estado de Usuarios">
            <Row gutter={16}>
              <Col span={8}>
                <Statistic
                  title="Activos"
                  value={stats.active_users}
                  valueStyle={{ color: '#52c41a', fontSize: 24 }}
                />
              </Col>
              <Col span={8}>
                <Statistic
                  title="Admins"
                  value={stats.admin_users}
                  valueStyle={{ color: '#1890ff', fontSize: 24 }}
                />
              </Col>
              <Col span={8}>
                <Statistic
                  title="Customers"
                  value={stats.customer_users}
                  valueStyle={{ color: '#722ed1', fontSize: 24 }}
                />
              </Col>
            </Row>
          </Card>
        </Col>
      </Row>

      {/* Recent Orders Table */}
      <Card title="Últimas Órdenes" extra={<Text type="secondary">Top 10</Text>}>
        <Table
          columns={ordersColumns}
          dataSource={stats.recent_orders}
          rowKey="id"
          pagination={false}
          scroll={{ x: 600 }}
        />
      </Card>
    </div>
  );
};

export default DashboardPage;

