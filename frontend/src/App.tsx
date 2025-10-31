import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { Layout } from 'antd';
import AppHeader from '@shared/components/Layout/Header';
import HomePage from './pages/HomePage';
import { ProductsPage } from './features/products/components/pages/ProductsPage';
import { ProductDetailPage } from './features/products/components/pages/ProductDetailPage';
import { CartProvider } from './features/Orders/context/CartContext';
import CheckoutPage from './features/Orders/pages/CheckoutPage';
import OrdersPage from './features/Orders/pages/OrdersPage';
import { AuthProvider } from './features/Auth/context/AuthContext';
import ProtectedRoute from './features/Auth/components/ProtectedRoute';
import LoginPage from './features/Auth/pages/LoginPage';
import RegisterPage from './features/Auth/pages/RegisterPage';
import ProfilePage from './features/Auth/pages/ProfilePage';
import DashboardPage from './features/Admin/pages/DashboardPage';
import ProductsManagementPage from './features/Admin/pages/ProductsManagementPage';
import OrdersManagementPage from './features/Admin/pages/OrdersManagementPage';

const { Content, Footer } = Layout;

const App: React.FC = () => {
  return (
    <AuthProvider>
      <CartProvider>
        <Router>
          <Layout style={{ minHeight: '100vh' }}>
            <AppHeader />

            <Content style={{ padding: '24px 50px' }}>
              <Routes>
                {/* Public Routes */}
                <Route path="/" element={<HomePage />} />
                <Route path="/products" element={<ProductsPage />} />
                <Route path="/products/:id" element={<ProductDetailPage />} />
                <Route path="/login" element={<LoginPage />} />
                <Route path="/register" element={<RegisterPage />} />
                
                {/* Protected Routes - Require Authentication */}
                <Route 
                  path="/checkout" 
                  element={
                    <ProtectedRoute>
                      <CheckoutPage />
                    </ProtectedRoute>
                  } 
                />
                <Route 
                  path="/orders" 
                  element={
                    <ProtectedRoute>
                      <OrdersPage />
                    </ProtectedRoute>
                  } 
                />
                <Route 
                  path="/profile" 
                  element={
                    <ProtectedRoute>
                      <ProfilePage />
                    </ProtectedRoute>
                  } 
                />
                
                {/* Admin Routes - Require Admin Role */}
                <Route 
                  path="/admin/dashboard" 
                  element={
                    <ProtectedRoute requireAdmin>
                      <DashboardPage />
                    </ProtectedRoute>
                  } 
                />
                <Route 
                  path="/admin/products" 
                  element={
                    <ProtectedRoute requireAdmin>
                      <ProductsManagementPage />
                    </ProtectedRoute>
                  } 
                />
                <Route 
                  path="/admin/orders" 
                  element={
                    <ProtectedRoute requireAdmin>
                      <OrdersManagementPage />
                    </ProtectedRoute>
                  } 
                />
                
                {/* 404 Not Found */}
                <Route path="*" element={<div style={{ textAlign: 'center', padding: '100px' }}>404 - Page Not Found</div>} />
              </Routes>
            </Content>

            <Footer style={{ textAlign: 'center', background: '#f0f2f5' }}>
              E-commerce Evolution ©2024 - 100% Complete 🎉
            </Footer>
          </Layout>
        </Router>
      </CartProvider>
    </AuthProvider>
  );
};

export default App;