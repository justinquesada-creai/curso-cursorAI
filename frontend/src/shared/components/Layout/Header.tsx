import React from 'react'
import { Layout, Menu, Badge, Button, Space, Typography, Dropdown, message } from 'antd'
import { 
  ShoppingCartOutlined, 
  UserOutlined, 
  ShopOutlined,
  LogoutOutlined,
  ShoppingOutlined,
  DashboardOutlined
} from '@ant-design/icons'
import { useNavigate, useLocation } from 'react-router-dom'
import { useCart } from '@/features/Orders/context/CartContext'
import { useAuth } from '@/features/Auth/context/AuthContext'

const { Header } = Layout
const { Title } = Typography

/**
 * AppHeader - Header principal de la aplicación
 * 
 * Muestra navegación, carrito, y autenticación.
 */
const AppHeader: React.FC = () => {
  const navigate = useNavigate()
  const location = useLocation()
  const { items } = useCart()
  const { user, logout } = useAuth()
  
  const cartItemsCount = items.reduce((total, item) => total + item.quantity, 0)
  const isAuthenticated = !!user

  const menuItems = [
    {
      key: '/',
      icon: <ShopOutlined />,
      label: 'Inicio',
      onClick: () => navigate('/')
    },
    {
      key: '/products',
      icon: <ShoppingOutlined />,
      label: 'Productos',
      onClick: () => navigate('/products')
    }
  ]

  const handleCartClick = () => {
    if (items.length === 0) {
      message.info('Tu carrito está vacío. ¡Agrega algunos productos!')
      navigate('/products')
    } else if (!isAuthenticated) {
      // Si no está logueado, redirigir a login
      message.warning('Debes iniciar sesión para continuar con tu compra')
      navigate('/login', { state: { from: '/checkout' } })
    } else {
      navigate('/checkout')
    }
  }

  const handleLoginClick = () => {
    navigate('/login')
  }

  const handleLogout = () => {
    logout()
    navigate('/')
  }

  const userMenuItems = [
    {
      key: 'profile',
      icon: <UserOutlined />,
      label: 'Mi Perfil',
      onClick: () => navigate('/profile')
    },
    {
      key: 'orders',
      icon: <ShoppingOutlined />,
      label: 'Mis Órdenes',
      onClick: () => navigate('/orders')
    },
    ...(user?.role === 'admin' ? [{
      key: 'admin',
      icon: <DashboardOutlined />,
      label: 'Panel Admin',
      onClick: () => navigate('/admin/dashboard')
    }] : []),
    {
      type: 'divider' as const
    },
    {
      key: 'logout',
      icon: <LogoutOutlined />,
      label: 'Cerrar Sesión',
      onClick: handleLogout,
      danger: true
    }
  ]

  return (
    <Header style={{ 
      display: 'flex', 
      alignItems: 'center', 
      justifyContent: 'space-between',
      padding: '0 24px',
      background: '#fff',
      borderBottom: '1px solid #f0f0f0',
      boxShadow: '0 2px 8px rgba(0,0,0,0.06)'
    }}>
      <div style={{ display: 'flex', alignItems: 'center', flex: 1 }}>
        <Title 
          level={3} 
          style={{ 
            margin: 0, 
            marginRight: '32px',
            color: '#1890ff',
            cursor: 'pointer'
          }}
          onClick={() => navigate('/')}
        >
          🛒 E-commerce
        </Title>
        
        <Menu
          theme="light"
          mode="horizontal"
          selectedKeys={[location.pathname]}
          items={menuItems}
          style={{ 
            border: 'none',
            background: 'transparent',
            flex: 1
          }}
        />
      </div>

      <Space size="middle">
        {/* Carrito */}
        <Badge count={cartItemsCount} size="small" showZero={false}>
          <Button 
            type="text" 
            icon={<ShoppingCartOutlined />}
            onClick={handleCartClick}
          >
            Carrito
          </Button>
        </Badge>

        {/* Usuario */}
        {isAuthenticated ? (
          <Dropdown menu={{ items: userMenuItems }} placement="bottomRight">
            <Button 
              type="text" 
              icon={<UserOutlined />}
            >
              {user?.email?.split('@')[0]}
            </Button>
          </Dropdown>
        ) : (
          <Space>
            <Button onClick={() => navigate('/register')}>
              Registrarse
            </Button>
            <Button 
              type="primary"
              onClick={handleLoginClick}
            >
              Ingresar
            </Button>
          </Space>
        )}
      </Space>
    </Header>
  )
}

export default AppHeader
