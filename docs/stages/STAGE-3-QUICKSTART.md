# ⚡ STAGE 3 - QUICKSTART GUIDE

> **Setup rápido para Stage 3: Orders & Cart System**  
> **Tiempo estimado**: 15-20 minutos

---

## 📋 CHECKLIST PRE-INICIO

Antes de empezar, verifica que tienes:

- [x] ✅ **Stage 1 completada** (Products module)
- [x] ✅ **Stage 2 completada** (Users module + JWT)
- [x] ✅ Backend corriendo en `http://localhost:8000`
- [x] ✅ Al menos 1 usuario registrado
- [x] ✅ Al menos 3 productos en la base de datos

---

## 🚀 SETUP RÁPIDO (5 minutos)

### Backend Setup

```bash
# 1. Activar entorno virtual
cd backend

# Windows CMD:
venv\Scripts\activate.bat

# Windows PowerShell:
.\venv\Scripts\Activate.ps1

# Linux/Mac:
source venv/bin/activate

# 2. Verificar que estás en Stage 3
# (debe tener src/orders/ directory)
ls src/orders/

# 3. Inicializar database Stage 3
python setup_stage3.py

# Deberías ver:
# ✅ Database reset and tables created successfully
# ✅ Users seeded successfully
# ✅ Products seeded successfully  
# ✅ Orders seeded successfully

# 4. Iniciar servidor
python main.py

# Deberías ver:
# 🚀 Starting E-commerce Evolution API...
# ✅ Database initialized
# INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Frontend Setup

```bash
# 1. Ir a frontend
cd frontend

# 2. Instalar dependencias (si no lo hiciste)
npm install

# 3. Verificar .env
# Crear archivo .env si no existe:
VITE_API_URL=http://localhost:8000

# 4. Iniciar dev server
npm run dev

# Deberías ver:
# VITE v... ready in ...ms
# ➜  Local:   http://localhost:5173/
```

---

## 🧪 VERIFICACIÓN RÁPIDA (5 minutos)

### Backend - Test APIs

```bash
# Abrir Swagger UI
http://localhost:8000/docs

# 1. Login como customer
POST /users/login
{
  "email": "customer@ecommerce.com",
  "password": "customer123"
}

# Copiar el access_token

# 2. Click en "Authorize" (candado arriba)
# Pegar token en el campo

# 3. Test: Crear orden
POST /orders/
{
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    }
  ]
}

# ✅ Debería retornar orden creada con status "pending"

# 4. Test: Ver mis órdenes
GET /orders/

# ✅ Debería mostrar la orden que acabas de crear
```

### Frontend - Test UI

```bash
# Abrir navegador
http://localhost:5173

# 1. Test: Ver productos
# ✅ Debería mostrar lista de productos

# 2. Test: Agregar al carrito
# - Click en botón "Agregar al Carrito"
# - Debería aparecer notificación de éxito
# - Icon de carrito debería mostrar contador

# 3. Test: Ver carrito
# - Click en icon de carrito (sidebar derecho)
# - Debería ver productos agregados
# - Probar cambiar cantidad
# - Probar eliminar item

# 4. Test: Checkout (requiere login)
# - Click "Proceder al Pago"
# - Debería pedir login (si no estás logueado)
# - O ir a página de checkout

# 5. Test: Persistencia
# - Refresh página (F5)
# - ✅ Carrito debería mantenerse (localStorage)
```

---

## 📊 FEATURES STAGE 3

### Backend ✅

```
✅ Orders Module (Clean Architecture)
   ├── POST   /orders         Create order
   ├── GET    /orders         List my orders
   ├── GET    /orders/{id}    Get order detail
   └── PATCH  /orders/{id}/status  Update status (admin)

✅ Stock Validation
   - Verifica stock antes de crear orden
   - Actualiza stock después de orden
   - Error si stock insuficiente

✅ Order Status Workflow
   - pending → completed
   - pending → cancelled
   - No completed → cancelled
   - No cancelled → completed
```

### Frontend ✅

```
✅ Cart Context (Estado Global)
   - Add to cart
   - Remove from cart
   - Update quantity
   - Clear cart
   - Auto-calculate total
   - localStorage persistence

✅ Cart Components
   - Cart drawer/sidebar
   - CartItem component
   - Add to cart buttons

✅ Checkout Flow
   - CheckoutPage
   - Order confirmation
   - API integration
```

---

## 🐛 TROUBLESHOOTING

### Error: "Product not found"
```
Causa: No hay productos en la base de datos
Solución:
cd backend
python setup_stage3.py  # Re-seed database
```

### Error: "Not enough stock"
```
Causa: Stock insuficiente del producto
Solución:
1. Ver stock actual en GET /products
2. Reducir quantity en la orden
3. O actualizar stock del producto (admin)
```

### Error: "Could not validate credentials" (401)
```
Causa: Token JWT inválido o expirado
Solución:
1. Login de nuevo: POST /users/login
2. Copiar nuevo access_token
3. Actualizar en "Authorize" button
```

### Frontend: Carrito vacío después de refresh
```
Causa: localStorage no está funcionando
Solución:
1. Abrir DevTools (F12)
2. Application > Local Storage
3. Verificar que existe key "cart"
4. Si no existe, revisar CartContext.tsx
```

### Frontend: "Network Error" al crear orden
```
Causa: Backend no está corriendo o CORS issue
Solución:
1. Verificar backend: http://localhost:8000/health
2. Verificar VITE_API_URL en .env
3. Verificar CORS en backend/main.py
```

---

## 📁 ARCHIVOS CLAVE STAGE 3

### Backend:
```
✅ backend/src/orders/                    - Orders module
✅ backend/src/shared/database.py         - OrderModel imports
✅ backend/main.py                        - orders_router included
✅ backend/setup_stage3.py                - Database seeding
```

### Frontend:
```
✅ frontend/src/features/Orders/context/CartContext.tsx
✅ frontend/src/features/Orders/components/Cart.tsx
✅ frontend/src/features/Orders/components/CartItem.tsx
✅ frontend/src/features/Orders/pages/CheckoutPage.tsx
⏳ frontend/src/features/Orders/pages/OrdersPage.tsx  (pendiente)
⏳ frontend/src/features/Orders/components/OrderCard.tsx  (pendiente)
```

---

## 🎯 SIGUIENTE PASO

Una vez verificado que Stage 3 funciona:

**Opción 1**: Completar Frontend Stage 3
```bash
# Crear OrdersPage y OrderCard
# Ver: docs/stages/STAGE-3-README.md
```

**Opción 2**: Continuar a Stage 4
```bash
# Authentication frontend + Protected routes
# Ver: docs/stages/STAGE-4-README.md
```

---

## 📚 DOCUMENTACIÓN COMPLETA

- **Full Guide**: `docs/stages/STAGE-3-README.md`
- **Backend Code**: `backend/src/orders/`
- **Frontend Code**: `frontend/src/features/Orders/`
- **API Docs**: `http://localhost:8000/docs`

---

## ✅ CHECKLIST DE COMPLETITUD

### Backend (100%):
- [x] Orders module con Clean Architecture
- [x] Stock validation implementada
- [x] Order status workflow funcionando
- [x] 4 endpoints funcionando
- [x] Database relationships correctas

### Frontend (~70%):
- [x] CartContext implementado
- [x] Cart components funcionando
- [x] CheckoutPage con API integration
- [x] localStorage persistence
- [ ] OrdersPage (historial) - **Pendiente**
- [ ] OrderCard component - **Pendiente**

---

**Tiempo total de setup**: 15-20 minutos  
**Estado**: ✅ Backend 100% | ⏳ Frontend 70%

**¿Problemas?** Revisa la sección Troubleshooting o consulta el README completo.

