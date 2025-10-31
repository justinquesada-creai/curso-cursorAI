import React, { useState, useEffect } from 'react';
import { Card, Form, Input, Button, Typography, Space, Divider } from 'antd';
import { MailOutlined, LockOutlined, LoginOutlined } from '@ant-design/icons';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { LoginCredentials } from '../types';

const { Title, Text } = Typography;

// ============================================
// LOGIN PAGE COMPONENT
// ============================================

const LoginPage: React.FC = () => {
  const { login, isAuthenticated, isLoading } = useAuth();
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();
  const [form] = Form.useForm();

  // Redirect if already authenticated
  useEffect(() => {
    if (isAuthenticated && !isLoading) {
      navigate('/');
    }
  }, [isAuthenticated, isLoading, navigate]);

  const onFinish = async (values: LoginCredentials) => {
    setLoading(true);
    try {
      await login(values);
      // Redirect will happen automatically after successful login
      navigate('/');
    } catch (error) {
      // Error message already shown by AuthContext
      console.error('Login error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ 
      display: 'flex', 
      justifyContent: 'center', 
      alignItems: 'center', 
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      padding: '20px'
    }}>
      <Card 
        style={{ 
          width: '100%', 
          maxWidth: 450,
          boxShadow: '0 10px 40px rgba(0,0,0,0.1)',
          borderRadius: '12px'
        }}
      >
        <Space direction="vertical" size="large" style={{ width: '100%' }}>
          {/* Header */}
          <div style={{ textAlign: 'center' }}>
            <LoginOutlined style={{ fontSize: 48, color: '#1890ff', marginBottom: 16 }} />
            <Title level={2} style={{ margin: 0 }}>
              Iniciar Sesión
            </Title>
            <Text type="secondary">
              Ingresa tus credenciales para continuar
            </Text>
          </div>

          {/* Form */}
          <Form
            form={form}
            name="login"
            layout="vertical"
            onFinish={onFinish}
            autoComplete="off"
          >
            <Form.Item
              name="email"
              rules={[
                { required: true, message: 'Por favor ingresa tu email' },
                { type: 'email', message: 'Email no válido' }
              ]}
            >
              <Input 
                prefix={<MailOutlined />}
                placeholder="Email"
                size="large"
              />
            </Form.Item>

            <Form.Item
              name="password"
              rules={[
                { required: true, message: 'Por favor ingresa tu contraseña' },
                { min: 6, message: 'La contraseña debe tener al menos 6 caracteres' }
              ]}
            >
              <Input.Password
                prefix={<LockOutlined />}
                placeholder="Contraseña"
                size="large"
              />
            </Form.Item>

            <Form.Item>
              <Button 
                type="primary" 
                htmlType="submit" 
                loading={loading}
                block
                size="large"
                style={{ height: 48 }}
              >
                Iniciar Sesión
              </Button>
            </Form.Item>
          </Form>

          <Divider style={{ margin: '12px 0' }}>o</Divider>

          {/* Register Link */}
          <div style={{ textAlign: 'center' }}>
            <Text>
              ¿No tienes cuenta?{' '}
              <Link to="/register">
                <Button type="link" style={{ padding: 0 }}>
                  Regístrate aquí
                </Button>
              </Link>
            </Text>
          </div>

          {/* Demo Credentials */}
          <Card 
            size="small" 
            style={{ 
              background: '#f0f5ff', 
              border: '1px solid #d6e4ff' 
            }}
          >
            <Text strong style={{ display: 'block', marginBottom: 8 }}>
              Credenciales de prueba:
            </Text>
            <Text style={{ display: 'block', fontSize: 12 }}>
              <strong>Customer:</strong> customer@ecommerce.com / customer123
            </Text>
            <Text style={{ display: 'block', fontSize: 12 }}>
              <strong>Admin:</strong> admin@ecommerce.com / admin123
            </Text>
          </Card>
        </Space>
      </Card>
    </div>
  );
};

export default LoginPage;

