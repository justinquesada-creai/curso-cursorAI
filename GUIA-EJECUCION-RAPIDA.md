# 🚀 GUÍA DE EJECUCIÓN RÁPIDA
## Proyecto E-commerce Evolution - 100% Completado

> **¡3 minutos para ejecutar el proyecto completo!**

---

## ✅ PRE-REQUISITOS

```bash
✅ Python 3.11+ instalado
✅ Node.js 18+ instalado  
✅ npm o pnpm instalado
✅ Git instalado (opcional)
```

**Verificar**:
```bash
python --version    # Debe ser 3.11+
node --version      # Debe ser 18+
npm --version       # Cualquier versión reciente
```

---

## 🔥 PASO 1: SETUP BACKEND (2 minutos)

### Opción A: Primera vez
```bash
cd backend

# Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate.bat         # Windows CMD
# o
.\venv\Scripts\Activate.ps1       # Windows PowerShell
# o  
source venv/bin/activate          # Linux/Mac

# Instalar dependencias
pip install -r requirements.txt

# Inicializar base de datos con datos de prueba
python setup_stage3.py

# Ejecutar backend
python main.py
```

### Opción B: Si ya configuraste antes
```bash
cd backend
venv\Scripts\activate.bat         # Windows CMD
python main.py
```

**✅ Backend corriendo en**: `http://localhost:8000`  
**📄 API Docs**: `http://localhost:8000/docs`

---

## 🎨 PASO 2: SETUP FRONTEND (1 minuto)

### Opción A: Primera vez
```bash
# En una NUEVA terminal
cd frontend

# Instalar dependencias
npm install
# o
pnpm install

# Ejecutar frontend
npm run dev
# o
pnpm dev
```

### Opción B: Si ya configuraste antes
```bash
cd frontend
npm run dev
```

**✅ Frontend corriendo en**: `http://localhost:3000`

---

## 🎉 PASO 3: ABRIR APLICACIÓN

1. Abre tu navegador
2. Ve a: `http://localhost:3000`
3. ¡Listo! La aplicación está funcionando

---

## 👤 CREDENCIALES DE PRUEBA

### Para testing normal:
```
Email:    customer@ecommerce.com
Password: customer123
```

### Para testing como admin:
```
Email:    admin@ecommerce.com
Password: admin123
```

---

## 📍 RUTAS DISPONIBLES

### Public (sin login):
```
/              → Homepage
/products      → Lista de productos
/products/:id  → Detalle de producto
/login         → Iniciar sesión
/register      → Registrarse
```

### Protected (requiere login):
```
/checkout      → Finalizar compra
/orders        → Mis órdenes
/profile       → Mi perfil
```

### Admin only (requiere login como admin):
```
/admin/dashboard  → Dashboard con métricas
/admin/products   → Gestión de productos (CRUD + Bulk)
/admin/orders     → Gestión de órdenes
```

---

## 🧪 FLUJO DE TESTING COMPLETO

### Test como Customer:
```
1. Abrir http://localhost:3000
2. Click "Register" → Crear cuenta nueva
3. Ver productos en /products
4. Click en un producto → Ver detalle
5. Click "Add to Cart" → Agregar al carrito
6. Click en icono de carrito → Ver carrito
7. Click "Checkout" → Proceder al pago
8. Llenar formulario → Click "Confirmar Pedido"
9. Ver confirmación de orden
10. Ir a /orders → Ver historial de órdenes
11. Ir a /profile → Ver perfil
12. Click "Logout" → Cerrar sesión
```

### Test como Admin:
```
1. Login con admin@ecommerce.com / admin123
2. Ir a /admin/dashboard
   → Ver métricas (revenue, orders, products, users)
3. Ir a /admin/products
   → Ver tabla de productos
   → Click "Create Product" → Crear nuevo producto
   → Click "Edit" → Editar producto existente
   → Seleccionar varios → "Actualizar Precios" (bulk)
   → Seleccionar varios → "Actualizar Stock" (bulk)
   → Click "Delete" → Eliminar producto
4. Ir a /admin/orders
   → Ver tabla de órdenes
   → Click "Completar" → Cambiar status de orden
   → Click "Cancelar" → Cancelar orden
5. Click "Logout"
```

---

## 🔍 ENDPOINTS PRINCIPALES

### Products:
```
GET    /products              → Lista productos
GET    /products/{id}         → Detalle producto
POST   /products              → Crear (admin)
PUT    /products/{id}         → Actualizar (admin)
DELETE /products/{id}         → Eliminar (admin)
PATCH  /products/admin/bulk-update-prices  → Bulk prices (admin)
PATCH  /products/admin/bulk-update-stock   → Bulk stock (admin)
```

### Users:
```
POST   /users/register        → Registrarse
POST   /users/login           → Login (retorna JWT)
GET    /users/profile/{id}    → Ver perfil
```

### Orders:
```
POST   /orders/               → Crear orden (auth)
GET    /orders/               → Mis órdenes (auth)
GET    /orders/{id}           → Detalle orden (auth)
PATCH  /orders/{id}/status    → Cambiar status (admin)
```

### Dashboard:
```
GET    /dashboard/stats       → Estadísticas completas (admin)
```

---

## ⚡ COMANDOS RÁPIDOS

### Reiniciar base de datos:
```bash
cd backend
venv\Scripts\activate.bat
python setup_stage3.py
```

### Ver API docs:
```
http://localhost:8000/docs
```

### Limpiar y reinstalar (si hay problemas):

**Backend**:
```bash
cd backend
rmdir /s /q venv           # Windows
# o
rm -rf venv                # Linux/Mac

python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
python setup_stage3.py
```

**Frontend**:
```bash
cd frontend
rmdir /s /q node_modules   # Windows
# o
rm -rf node_modules        # Linux/Mac

npm install
# o
pnpm install
```

---

## 🐛 TROUBLESHOOTING

### Backend no inicia:
```bash
# Verifica que el puerto 8000 esté libre
# Windows:
netstat -ano | findstr :8000

# Activa el venv correctamente
cd backend
venv\Scripts\activate.bat

# Verifica que main.py existe
dir main.py

# Reinstala dependencias
pip install -r requirements.txt --force-reinstall
```

### Frontend no inicia:
```bash
# Verifica que el puerto 3000 esté libre
# Reinstala dependencias
cd frontend
rm -rf node_modules package-lock.json
npm install

# Verifica variables de entorno
# Crear .env si no existe:
echo VITE_API_URL=http://localhost:8000 > .env
```

### Error de CORS:
```bash
# El backend ya tiene CORS configurado
# Verifica que el backend esté en http://localhost:8000
# Verifica que el frontend apunte a esa URL
```

### Error 401 Unauthorized:
```bash
# Verifica que estés loggeado
# Ve a /login y vuelve a iniciar sesión
# El token se guarda automáticamente en localStorage
```

### Error de imports en Python:
```bash
# Asegúrate de estar en el directorio correcto
cd backend

# Asegúrate de que el venv esté activado
venv\Scripts\activate.bat

# Ejecuta desde el directorio backend:
python main.py
# NO: python backend/main.py
```

---

## 📊 ARQUITECTURA RÁPIDA

### Backend:
```
FastAPI + SQLAlchemy + SQLite + JWT
├── Clean Architecture (3 capas)
├── Products module (CRUD + Bulk)
├── Users module (Auth + JWT)
├── Orders module (Create + Status)
└── Dashboard (Metrics API)
```

### Frontend:
```
React + TypeScript + Vite + Ant Design
├── Feature-Based Architecture
├── Products feature
├── Orders feature (Cart + History)
├── Auth feature (Login/Register)
└── Admin feature (Dashboard + Management)
```

---

## 🎯 CARACTERÍSTICAS PRINCIPALES

```
✅ CRUD completo de productos
✅ Sistema de carrito con localStorage
✅ Checkout y creación de órdenes
✅ Autenticación JWT
✅ Roles (customer/admin)
✅ Protected routes (frontend + backend)
✅ Dashboard administrativo
✅ Gestión de productos (CRUD + Bulk ops)
✅ Gestión de órdenes
✅ Stock management
✅ Métricas del negocio
✅ Clean Architecture
✅ SOLID principles
✅ 0 SQL Injection
✅ Decimal precision for money
✅ Error handling
✅ Loading states
✅ Responsive design
```

---

## 📚 MÁS INFORMACIÓN

- **Documentación completa**: `docs/INDICE-DOCUMENTACION.md`
- **Estado del proyecto**: `PROYECTO-100-COMPLETADO.md`
- **README principal**: `README.md`

---

## ✅ CHECKLIST DE EJECUCIÓN

```
[ ] Backend ejecutándose en http://localhost:8000
[ ] Frontend ejecutándose en http://localhost:3000
[ ] Puedo acceder a http://localhost:3000 en el navegador
[ ] Puedo ver la lista de productos
[ ] Puedo hacer login con las credenciales de prueba
[ ] Puedo agregar productos al carrito
[ ] Puedo crear una orden
[ ] Puedo ver mi historial de órdenes (customer)
[ ] Puedo acceder al dashboard admin (admin)
[ ] Puedo gestionar productos como admin
```

---

## 🎊 ¡LISTO!

**El proyecto está 100% funcional y listo para usar.**

**¿Tienes problemas?**
1. Revisa el troubleshooting arriba
2. Verifica que ambos servidores estén corriendo
3. Revisa la consola del navegador (F12)
4. Revisa la terminal del backend para errores

**¿Todo funciona?**
¡Felicidades! Tienes un e-commerce completo funcionando con:
- Clean Architecture
- JWT Authentication
- Role-Based Access Control
- Admin Panel
- Dashboard con métricas
- Gestión completa de productos y órdenes

---

**Tiempo total de setup**: ~3 minutos  
**Versión**: 1.0.0 (Production Ready)  
**Estado**: ✅ 100% Completado

**¡Disfruta explorando el proyecto!** 🚀

