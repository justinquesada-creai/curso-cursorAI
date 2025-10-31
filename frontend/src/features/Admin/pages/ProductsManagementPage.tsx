import React, { useState, useEffect } from 'react';
import { Table, Button, Space, message, Popconfirm, Tag, Input, Modal, Form, InputNumber, Typography } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined, ReloadOutlined, DollarOutlined, ShoppingOutlined } from '@ant-design/icons';
import apiClient from '@/shared/services/apiClient';
import { formatPrice } from '@/shared/types';

const { Title } = Typography;
const { Search } = Input;

interface Product {
  id: number;
  name: string;
  price: number;
  stock: number;
  category: string;
  description: string;
  is_active: boolean;
}

const ProductsManagementPage: React.FC = () => {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(false);
  const [isModalVisible, setIsModalVisible] = useState(false);
  const [editingProduct, setEditingProduct] = useState<Product | null>(null);
  const [selectedRowKeys, setSelectedRowKeys] = useState<React.Key[]>([]);
  const [bulkModalVisible, setBulkModalVisible] = useState(false);
  const [bulkType, setBulkType] = useState<'price' | 'stock'>('price');
  const [form] = Form.useForm();
  const [bulkForm] = Form.useForm();

  const fetchProducts = async () => {
    setLoading(true);
    try {
      const response = await apiClient.get<{ products: Product[] }>('/products');
      setProducts(response.products || []);
    } catch (error: any) {
      message.error(error.message || 'Error al cargar productos');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProducts();
  }, []);

  const handleCreate = () => {
    setEditingProduct(null);
    form.resetFields();
    setIsModalVisible(true);
  };

  const handleEdit = (product: Product) => {
    setEditingProduct(product);
    form.setFieldsValue(product);
    setIsModalVisible(true);
  };

  const handleDelete = async (id: number) => {
    try {
      await apiClient.delete(`/products/${id}`);
      message.success('Producto eliminado');
      fetchProducts();
    } catch (error: any) {
      message.error(error.message || 'Error al eliminar producto');
    }
  };

  const handleModalOk = async () => {
    try {
      const values = await form.validateFields();
      setLoading(true);

      if (editingProduct) {
        await apiClient.put(`/products/${editingProduct.id}`, values);
        message.success('Producto actualizado');
      } else {
        await apiClient.post('/products', values);
        message.success('Producto creado');
      }

      setIsModalVisible(false);
      fetchProducts();
    } catch (error: any) {
      message.error(error.message || 'Error al guardar producto');
    } finally {
      setLoading(false);
    }
  };

  const handleBulkOperation = (type: 'price' | 'stock') => {
    if (selectedRowKeys.length === 0) {
      message.warning('Selecciona al menos un producto');
      return;
    }
    setBulkType(type);
    bulkForm.resetFields();
    setBulkModalVisible(true);
  };

  const handleBulkModalOk = async () => {
    try {
      const values = await bulkForm.validateFields();
      setLoading(true);

      const endpoint = bulkType === 'price' 
        ? '/products/admin/bulk-update-prices'
        : '/products/admin/bulk-update-stock';

      const payload = bulkType === 'price'
        ? {
            product_ids: selectedRowKeys,
            price_adjustment: values.adjustment,
            adjustment_type: values.type
          }
        : {
            product_ids: selectedRowKeys,
            stock_adjustment: values.adjustment,
            adjustment_type: values.type
          };

      const response = await apiClient.patch(endpoint, payload);
      message.success(`${response.affected_products} productos actualizados`);
      
      setBulkModalVisible(false);
      setSelectedRowKeys([]);
      fetchProducts();
    } catch (error: any) {
      message.error(error.message || 'Error en operación bulk');
    } finally {
      setLoading(false);
    }
  };

  const columns = [
    {
      title: 'ID',
      dataIndex: 'id',
      key: 'id',
      width: 70,
    },
    {
      title: 'Nombre',
      dataIndex: 'name',
      key: 'name',
      width: 200,
    },
    {
      title: 'Precio',
      dataIndex: 'price',
      key: 'price',
      render: (price: number) => `$${formatPrice(price)}`,
      width: 100,
    },
    {
      title: 'Stock',
      dataIndex: 'stock',
      key: 'stock',
      render: (stock: number) => (
        <Tag color={stock > 0 ? 'success' : 'error'}>
          {stock}
        </Tag>
      ),
      width: 80,
    },
    {
      title: 'Categoría',
      dataIndex: 'category',
      key: 'category',
      width: 120,
    },
    {
      title: 'Estado',
      dataIndex: 'is_active',
      key: 'is_active',
      render: (active: boolean) => (
        <Tag color={active ? 'success' : 'default'}>
          {active ? 'Activo' : 'Inactivo'}
        </Tag>
      ),
      width: 90,
    },
    {
      title: 'Acciones',
      key: 'actions',
      render: (_: any, record: Product) => (
        <Space>
          <Button
            type="link"
            icon={<EditOutlined />}
            onClick={() => handleEdit(record)}
          >
            Editar
          </Button>
          <Popconfirm
            title="¿Eliminar producto?"
            onConfirm={() => handleDelete(record.id)}
            okText="Sí"
            cancelText="No"
          >
            <Button type="link" danger icon={<DeleteOutlined />}>
              Eliminar
            </Button>
          </Popconfirm>
        </Space>
      ),
      width: 180,
    },
  ];

  return (
    <div style={{ padding: '24px' }}>
      <div style={{ marginBottom: 24, display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap' }}>
        <Title level={2} style={{ margin: 0 }}>
          Gestión de Productos
        </Title>
        <Space wrap>
          <Button icon={<ReloadOutlined />} onClick={fetchProducts}>
            Recargar
          </Button>
          <Button type="primary" icon={<PlusOutlined />} onClick={handleCreate}>
            Crear Producto
          </Button>
        </Space>
      </div>

      {selectedRowKeys.length > 0 && (
        <div style={{ marginBottom: 16, padding: '12px', background: '#e6f7ff', borderRadius: '4px' }}>
          <Space>
            <span>{selectedRowKeys.length} productos seleccionados</span>
            <Button 
              icon={<DollarOutlined />}
              onClick={() => handleBulkOperation('price')}
            >
              Actualizar Precios
            </Button>
            <Button 
              icon={<ShoppingOutlined />}
              onClick={() => handleBulkOperation('stock')}
            >
              Actualizar Stock
            </Button>
          </Space>
        </div>
      )}

      <Table
        columns={columns}
        dataSource={products}
        rowKey="id"
        loading={loading}
        rowSelection={{
          selectedRowKeys,
          onChange: setSelectedRowKeys,
        }}
        scroll={{ x: 1000 }}
        pagination={{ pageSize: 10 }}
      />

      {/* Create/Edit Modal */}
      <Modal
        title={editingProduct ? 'Editar Producto' : 'Crear Producto'}
        open={isModalVisible}
        onOk={handleModalOk}
        onCancel={() => setIsModalVisible(false)}
        okText="Guardar"
        cancelText="Cancelar"
      >
        <Form form={form} layout="vertical">
          <Form.Item
            name="name"
            label="Nombre"
            rules={[{ required: true, message: 'Nombre requerido' }]}
          >
            <Input />
          </Form.Item>
          <Form.Item
            name="price"
            label="Precio"
            rules={[{ required: true, message: 'Precio requerido' }]}
          >
            <InputNumber min={0} step={0.01} style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item
            name="stock"
            label="Stock"
            rules={[{ required: true, message: 'Stock requerido' }]}
          >
            <InputNumber min={0} style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item
            name="category"
            label="Categoría"
            rules={[{ required: true, message: 'Categoría requerida' }]}
          >
            <Input />
          </Form.Item>
          <Form.Item
            name="description"
            label="Descripción"
          >
            <Input.TextArea rows={3} />
          </Form.Item>
        </Form>
      </Modal>

      {/* Bulk Operations Modal */}
      <Modal
        title={bulkType === 'price' ? 'Actualizar Precios en Lote' : 'Actualizar Stock en Lote'}
        open={bulkModalVisible}
        onOk={handleBulkModalOk}
        onCancel={() => setBulkModalVisible(false)}
        okText="Aplicar"
        cancelText="Cancelar"
      >
        <Form form={bulkForm} layout="vertical">
          <Form.Item
            name="type"
            label="Tipo de Ajuste"
            rules={[{ required: true }]}
          >
            <Input.Group compact>
              <Button 
                type={bulkForm.getFieldValue('type') === 'add' ? 'primary' : 'default'}
                onClick={() => bulkForm.setFieldsValue({ type: 'add' })}
              >
                {bulkType === 'price' ? 'Sumar' : 'Agregar'}
              </Button>
              <Button 
                type={bulkForm.getFieldValue('type') === (bulkType === 'price' ? 'multiply' : 'set') ? 'primary' : 'default'}
                onClick={() => bulkForm.setFieldsValue({ type: bulkType === 'price' ? 'multiply' : 'set' })}
              >
                {bulkType === 'price' ? 'Multiplicar' : 'Establecer'}
              </Button>
            </Input.Group>
          </Form.Item>
          <Form.Item
            name="adjustment"
            label={bulkType === 'price' ? 'Valor de Ajuste' : 'Cantidad'}
            rules={[{ required: true, message: 'Valor requerido' }]}
          >
            <InputNumber 
              step={bulkType === 'price' ? 0.01 : 1} 
              style={{ width: '100%' }} 
            />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
};

export default ProductsManagementPage;

