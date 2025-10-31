import React from 'react';
import { Card, Typography, Descriptions, Tag, Button, Space, Divider } from 'antd';
import { UserOutlined, LogoutOutlined, ShoppingOutlined, CrownOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const { Title, Text } = Typography;

const ProfilePage: React.FC = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  if (!user) {
    return null;
  }

  const getRoleTag = (role: string) => {
    return role === 'admin' ? (
      <Tag color="gold" icon={<CrownOutlined />}>Admin</Tag>
    ) : (
      <Tag color="blue" icon={<ShoppingOutlined />}>Customer</Tag>
    );
  };

  const getStatusTag = (isActive: boolean) => {
    return isActive ? (
      <Tag color="success">Activo</Tag>
    ) : (
      <Tag color="error">Inactivo</Tag>
    );
  };

  return (
    <div style={{ maxWidth: 800, margin: '40px auto', padding: '0 20px' }}>
      <Card>
        <Space direction="vertical" size="large" style={{ width: '100%' }}>
          {/* Header */}
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <Space>
              <UserOutlined style={{ fontSize: 48, color: '#1890ff' }} />
              <div>
                <Title level={2} style={{ margin: 0 }}>
                  Mi Perfil
                </Title>
                <Text type="secondary">Información de tu cuenta</Text>
              </div>
            </Space>
            {user.role === 'admin' && (
              <Button 
                type="primary" 
                onClick={() => navigate('/admin/dashboard')}
              >
                Admin Panel
              </Button>
            )}
          </div>

          <Divider />

          {/* User Information */}
          <Descriptions bordered column={1}>
            <Descriptions.Item label="ID">
              {user.id}
            </Descriptions.Item>
            <Descriptions.Item label="Nombre Completo">
              {user.full_name}
            </Descriptions.Item>
            <Descriptions.Item label="Email">
              {user.email}
            </Descriptions.Item>
            <Descriptions.Item label="Rol">
              {getRoleTag(user.role)}
            </Descriptions.Item>
            <Descriptions.Item label="Estado">
              {getStatusTag(user.is_active)}
            </Descriptions.Item>
            {user.created_at && (
              <Descriptions.Item label="Fecha de Registro">
                {new Date(user.created_at).toLocaleDateString('es-ES', {
                  year: 'numeric',
                  month: 'long',
                  day: 'numeric'
                })}
              </Descriptions.Item>
            )}
          </Descriptions>

          <Divider />

          {/* Actions */}
          <Space style={{ width: '100%', justifyContent: 'center' }} size="large">
            <Button 
              size="large"
              icon={<ShoppingOutlined />}
              onClick={() => navigate('/orders')}
            >
              Mis Órdenes
            </Button>
            <Button 
              size="large"
              onClick={() => navigate('/products')}
            >
              Ver Productos
            </Button>
            <Button 
              danger
              size="large"
              icon={<LogoutOutlined />}
              onClick={logout}
            >
              Cerrar Sesión
            </Button>
          </Space>
        </Space>
      </Card>
    </div>
  );
};

export default ProfilePage;

