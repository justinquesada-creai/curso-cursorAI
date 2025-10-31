import React from 'react'
import { Typography, Button } from 'antd'
import { ShoppingCartOutlined, RocketOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'

const { Title, Paragraph } = Typography

/**
 * HomePage - Landing page del e-commerce
 * 
 * Landing page simple que da bienvenida y redirige a la página de productos.
 */
const HomePage: React.FC = () => {
  const navigate = useNavigate()

  return (
    <div style={{ maxWidth: 1200, margin: '0 auto', padding: '40px 20px' }}>
      {/* Hero Section */}
      <div style={{ 
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', 
        padding: '80px 40px',
        borderRadius: '16px',
        marginBottom: '60px',
        color: 'white',
        textAlign: 'center',
        boxShadow: '0 10px 40px rgba(0,0,0,0.1)'
      }}>
        <RocketOutlined style={{ fontSize: '64px', marginBottom: '24px' }} />
        
        <Title level={1} style={{ color: 'white', margin: 0, fontSize: '48px' }}>
          E-commerce Evolution
        </Title>
        
        <Paragraph style={{ 
          fontSize: '20px', 
          color: 'white', 
          margin: '24px 0 40px',
          maxWidth: '600px',
          marginLeft: 'auto',
          marginRight: 'auto'
        }}>
          Bienvenido a nuestro e-commerce construido con Clean Architecture, React, y FastAPI
        </Paragraph>
        
        <Button 
          type="primary" 
          size="large"
          icon={<ShoppingCartOutlined />}
          onClick={() => navigate('/products')}
          style={{
            height: '56px',
            padding: '0 48px',
            fontSize: '18px',
            background: 'white',
            color: '#667eea',
            border: 'none',
            boxShadow: '0 4px 12px rgba(0,0,0,0.15)'
          }}
        >
          Ver Productos
        </Button>
      </div>

      {/* Features Section */}
      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))',
        gap: '24px',
        marginBottom: '60px'
      }}>
        <div style={{ 
          padding: '32px',
          background: 'white',
          borderRadius: '12px',
          boxShadow: '0 2px 8px rgba(0,0,0,0.06)',
          textAlign: 'center'
        }}>
          <div style={{ 
            fontSize: '48px', 
            marginBottom: '16px'
          }}>
            🛍️
          </div>
          <Title level={4}>Productos de Calidad</Title>
          <Paragraph style={{ color: '#666' }}>
            Catálogo completo con productos seleccionados
          </Paragraph>
        </div>

        <div style={{ 
          padding: '32px',
          background: 'white',
          borderRadius: '12px',
          boxShadow: '0 2px 8px rgba(0,0,0,0.06)',
          textAlign: 'center'
        }}>
          <div style={{ 
            fontSize: '48px', 
            marginBottom: '16px'
          }}>
            🔐
          </div>
          <Title level={4}>Compra Segura</Title>
          <Paragraph style={{ color: '#666' }}>
            Autenticación JWT y transacciones protegidas
          </Paragraph>
        </div>

        <div style={{ 
          padding: '32px',
          background: 'white',
          borderRadius: '12px',
          boxShadow: '0 2px 8px rgba(0,0,0,0.06)',
          textAlign: 'center'
        }}>
          <div style={{ 
            fontSize: '48px', 
            marginBottom: '16px'
          }}>
            ⚡
          </div>
          <Title level={4}>Rápido y Eficiente</Title>
          <Paragraph style={{ color: '#666' }}>
            Interfaz moderna construida con React
          </Paragraph>
        </div>

        <div style={{ 
          padding: '32px',
          background: 'white',
          borderRadius: '12px',
          boxShadow: '0 2px 8px rgba(0,0,0,0.06)',
          textAlign: 'center'
        }}>
          <div style={{ 
            fontSize: '48px', 
            marginBottom: '16px'
          }}>
            📦
          </div>
          <Title level={4}>Gestión de Órdenes</Title>
          <Paragraph style={{ color: '#666' }}>
            Historial completo y seguimiento en tiempo real
          </Paragraph>
        </div>
      </div>

      {/* Call to Action */}
      <div style={{ 
        background: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
        padding: '48px',
        borderRadius: '12px',
        textAlign: 'center',
        color: 'white'
      }}>
        <Title level={2} style={{ color: 'white', marginBottom: '16px' }}>
          ¿Listo para empezar?
        </Title>
        <Paragraph style={{ fontSize: '18px', color: 'white', marginBottom: '32px' }}>
          Explora nuestro catálogo y encuentra lo que necesitas
        </Paragraph>
        <Button 
          type="primary"
          size="large"
          onClick={() => navigate('/products')}
          style={{
            height: '48px',
            padding: '0 40px',
            fontSize: '16px',
            background: 'white',
            color: '#f5576c',
            border: 'none'
          }}
        >
          Ir a Productos
        </Button>
      </div>
    </div>
  )
}

export default HomePage