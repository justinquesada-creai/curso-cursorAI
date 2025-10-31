# ⚡ STAGE 4 - QUICKSTART GUIDE

> **Setup rápido para Stage 4: Security & Authorization**  
> **Tiempo estimado**: 10 minutos (backend ya está 100%)

---

## ✅ ESTADO ACTUAL

```
Backend Stage 4:  ████████████████████ 100% ✅
Frontend Stage 4: ░░░░░░░░░░░░░░░░░░░░   0% ⏳

Backend listo, Frontend por implementar
```

---

## 🚀 BACKEND VERIFICATION (5 min)

### 1. Verificar Authentication Middleware

```bash
# Iniciar backend
cd backend
venv\Scripts\activate.bat
python main.py

# Abrir: http://localhost:8000/docs
```

### 2. Test Protected Endpoints

```bash
# 1. Test sin token (debe fallar)
GET http://localhost:8000/orders/
Response: 401 Unauthorized ✅

# 2. Login para obtener token
POST http://localhost:8000/users/login
{
  "email": "customer@ecommerce.com",
  "password": "customer123"
}
Response: { "access_token": "eyJ..." } ✅

# 3. Test con token (debe funcionar)
GET http://localhost:8000/orders/
Authorization: Bearer eyJ...
Response: { "orders": [...] } ✅

# 4. Test admin endpoint como customer (debe fallar)
POST http://localhost:8000/products
Authorization: Bearer <customer_token>
Response: 403 Forbidden ✅

# 5. Login como admin
POST http://localhost:8000/users/login
{
  "email": "admin@ecommerce.com",
  "password": "admin123"
}

# 6. Test admin endpoint como admin (debe funcionar)
POST http://localhost:8000/products
Authorization: Bearer <admin_token>
{
  "name": "Test Product",
  "price": 99.99,
  "stock": 10,
  "category": "Test"
}
Response: 201 Created ✅
```

---

## 📋 BACKEND FEATURES COMPLETADAS

```
✅ Authentication Middleware
   - get_current_user() → Verifica JWT
   - require_admin() → Verifica rol admin
   - get_current_user_optional() → Auth opcional

✅ Protected Endpoints
   POST   /orders         → Auth required
   GET    /orders         → Auth required
   GET    /orders/{id}    → Auth required
   PATCH  /orders/{id}/status → Admin only

✅ Admin Products Endpoints
   POST   /products       → Admin only
   PUT    /products/{id}  → Admin only
   DELETE /products/{id}  → Admin only
```

---

## ⏳ FRONTEND POR IMPLEMENTAR

### Archivos a crear:

```
1. frontend/src/shared/services/apiClient.ts
   └─ Agregar JWT interceptors

2. frontend/src/features/Auth/types/index.ts
   └─ Definir User, LoginCredentials, etc.

3. frontend/src/features/Auth/context/AuthContext.tsx
   └─ Estado global de autenticación

4. frontend/src/features/Auth/components/ProtectedRoute.tsx
   └─ HOC para rutas protegidas

5. frontend/src/features/Auth/pages/LoginPage.tsx
   └─ Formulario de login

6. frontend/src/features/Auth/pages/RegisterPage.tsx
   └─ Formulario de registro

7. frontend/src/features/Auth/pages/ProfilePage.tsx
   └─ Página de perfil del usuario

8. frontend/src/App.tsx
   └─ Actualizar con AuthProvider + rutas
```

### Guía completa:
Ver: `frontend/STAGE-4-FRONTEND-GUIDE.md`

---

## 🐛 TROUBLESHOOTING

### Error: "Could not validate credentials" (401)
```
Causa: Token inválido, expirado o no enviado
Solución:
1. Verificar que el token esté en Authorization header
2. Formato: "Bearer <token>" (con espacio)
3. Hacer login de nuevo si expiró
```

### Error: "Admin access required" (403)
```
Causa: Usuario no es admin
Solución:
1. Verificar rol del usuario en DB
2. Usar credenciales admin:
   Email: admin@ecommerce.com
   Password: admin123
```

### Error: "Inactive user" (403)
```
Causa: Usuario desactivado en DB
Solución:
1. Verificar campo is_active en users table
2. Activar usuario en DB o crear uno nuevo
```

---

## 📚 DOCUMENTACIÓN

- **Full Guide**: `docs/stages/STAGE-4-README.md`
- **Frontend Guide**: `frontend/STAGE-4-FRONTEND-GUIDE.md`
- **Backend Code**: `backend/src/shared/middleware/auth.py`
- **API Docs**: `http://localhost:8000/docs`

---

## 🎯 SIGUIENTE PASO

**Implementar Frontend Auth** (3-4 horas):
```bash
# Ver guía paso a paso:
frontend/STAGE-4-FRONTEND-GUIDE.md

# Incluye:
- AuthContext implementation
- Login/Register pages
- Protected Routes
- JWT interceptors
- Profile page
```

O **Continuar a Stage 5 Backend**:
```bash
# Admin Panel APIs ya están listos
# Ver: STAGE-5-BACKEND-COMPLETED.md
```

---

**Backend Stage 4**: ✅ **100% LISTO**  
**Frontend Stage 4**: ⏳ **Por implementar**

**Código de referencia completo en**:
- `backend/src/shared/middleware/auth.py`
- `frontend/STAGE-4-FRONTEND-GUIDE.md`

