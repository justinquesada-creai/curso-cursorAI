# 🚀 ETAPA 2: GUÍA RÁPIDA PARA PRINCIPIANTES

## 📋 RESUMEN EJECUTIVO

Esta guía te llevará paso a paso para:
1. ✅ Configurar conexión del frontend con el backend
2. ✅ Crear componentes de productos
3. ✅ Implementar navegación entre páginas
4. ✅ Manejar loading y errores

**Tiempo estimado**: 1-2 horas
**Nivel**: Principiante (explicaciones detalladas)

---

## ✅ CHECKLIST RÁPIDO

### Backend (Ya completado)
- [x] Módulo Users con JWT authentication
- [x] Endpoints: /users/register, /users/login, /users/profile
- [x] Base de datos con tabla users
- [x] Admin user: admin@ecommerce.com / admin123

### Frontend (Por completar - 10 pasos)
- [ ] **PASO 1**: Setup inicial del proyecto
- [ ] **PASO 2**: Configurar API Client (axios)
- [ ] **PASO 3**: Variables de entorno (.env)
- [ ] **PASO 4**: Types de TypeScript
- [ ] **PASO 5**: Hook useProducts
- [ ] **PASO 6**: Componente ProductCard
- [ ] **PASO 7**: Componente ProductsList
- [ ] **PASO 8**: Página ProductsPage
- [ ] **PASO 9**: Página ProductDetailPage
- [ ] **PASO 10**: Routing y HomePage

---

## 🎯 ANTES DE EMPEZAR

### Requisito 1: Backend corriendo

```bash
# Terminal 1 - Backend
cd backend

# Activar entorno virtual:
# Windows CMD (recomendado):
venv\Scripts\activate.bat

# Windows PowerShell:
# .\venv\Scripts\Activate.ps1

# Linux/Mac:
# source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
python setup_stage2.py             # Solo primera vez
python main.py
```

Deberías ver: `Uvicorn running on http://0.0.0.0:8000`

### Requisito 2: Frontend corriendo

```bash
# Terminal 2 - Frontend (nueva terminal)
cd frontend
npm install                        # Solo primera vez
npm run dev
```

Deberías ver: `Local: http://localhost:5173/`

### Requisito 3: Verificar API

Abre en navegador: `http://localhost:8000/docs`
Deberías ver la documentación Swagger de la API.

---

## 📝 PASOS DETALLADOS

### PASO 1: Setup Inicial ⏱️ 5 minutos

**¿Qué haremos?**
Verificar que todo está instalado correctamente.

**Comandos**:
```bash
# En terminal frontend
cd frontend
node --version        # Debería ser v16+
npm --version         # Debería ser 8+
npm run dev           # Debería iniciar sin errores
```

**Verificar**:
- ✅ Navegador abre `http://localhost:5173/`
- ✅ Ves productos hardcodeados
- ✅ No hay errores en consola

---

### PASO 2: API Client ⏱️ 10 minutos

**¿Qué haremos?**
Configurar axios para comunicarnos con el backend.

**Archivo a editar**: `frontend/src/shared/services/apiClient.ts`

**Qué hacer**:
1. Abrir el archivo en tu editor
2. Borrar TODO el contenido
3. Copiar el código del README completo (sección PASO 2)
4. Guardar (Ctrl+S)

**Conceptos clave**:
- **axios**: Librería para hacer HTTP requests
- **interceptors**: Funciones que se ejecutan antes/después de cada petición
- **baseURL**: Dirección del backend (http://localhost:8000)

**Verificar**:
- ✅ No hay errores TypeScript en el editor
- ✅ `npm run dev` sigue corriendo sin errores

---

### PASO 3: Variables de Entorno ⏱️ 3 minutos

**¿Qué haremos?**
Crear archivo `.env` para configuraciones.

**Archivo a crear**: `frontend/.env`

**Contenido**:
```env
VITE_API_URL=http://localhost:8000
```

**¿Por qué?**
- Separar configuraciones del código
- Diferente URL en desarrollo vs producción
- Fácil de cambiar sin tocar código

**Verificar**:
1. Detener `npm run dev` (Ctrl+C)
2. Volver a iniciar: `npm run dev`
3. Debería iniciar normalmente

---

### PASO 4: TypeScript Types ⏱️ 5 minutos

**¿Qué haremos?**
Definir la "forma" de nuestros datos con TypeScript.

**Crear**: `frontend/src/shared/types/index.ts`

**¿Por qué TypeScript?**
- Autocomplete en el editor
- Detecta errores antes de ejecutar
- Documentación automática

**Ejemplo práctico**:
```typescript
// Con TypeScript:
const product: Product = {
  id: 1,
  name: "Laptop",
  price: 899.99,
  // ... TypeScript te ayuda con los demás campos
};

// Sin TypeScript:
const product = {
  id: 1,
  // ... ¿qué más necesito? ¿cómo se llama el campo de precio?
};
```

**Verificar**:
- ✅ Archivo creado sin errores
- ✅ Puedes importarlo: `import { Product } from '@/shared/types'`

---

### PASO 5: Hook useProducts ⏱️ 15 minutos

**¿Qué haremos?**
Crear un hook personalizado para manejar productos.

**¿Qué es un hook?**
Una función React que:
- Guarda datos (useState)
- Hace peticiones a la API
- Maneja loading/error states
- Se puede reutilizar

**Crear estructura**:
```
src/features/
  └── Products/
      ├── hooks/
      │   └── useProducts.ts    ← Crear aquí
      ├── components/           ← Crearemos después
      └── pages/                ← Crearemos después
```

**Flujo del hook**:
```
1. Componente llama useProducts()
2. Hook hace GET /products
3. Mientras espera, loading = true
4. Si OK: products = [...]
5. Si error: error = "mensaje"
6. Hook retorna { products, loading, error }
7. Componente muestra según el estado
```

---

### PASO 6-10: Componentes y Páginas ⏱️ 40 minutos

Los siguientes pasos crean la interfaz visual:

**PASO 6: ProductCard** - Tarjeta de un producto
**PASO 7: ProductsList** - Lista de productos con filtros
**PASO 8: ProductsPage** - Página principal
**PASO 9: ProductDetailPage** - Detalle de un producto
**PASO 10: Routing** - Navegación entre páginas

Cada paso está explicado detalladamente en el README completo.

---

## 🧪 VERIFICACIÓN FINAL

### Checklist de Funcionalidad

Después de completar todos los pasos:

- [ ] **Homepage**: Muestra hero y botón "Explorar Productos"
- [ ] **Productos**: `/products` carga lista desde backend
- [ ] **Loading**: Se muestra spinner mientras carga
- [ ] **Filtros**: Búsqueda por nombre funciona
- [ ] **Categorías**: Filtro de categoría funciona
- [ ] **Detalle**: Click en producto va a `/products/:id`
- [ ] **Navegación**: Botón "Volver" funciona
- [ ] **Errores**: Se manejan apropiadamente

### Verificar en DevTools

Abre DevTools (F12) → Pestaña Network:
- ✅ Ves peticiones a `http://localhost:8000/products`
- ✅ Status 200 (éxito)
- ✅ Response tiene array de productos

Pestaña Console:
- ✅ Ves logs: "📤 Enviando petición a: /products"
- ✅ Ves logs: "✅ Respuesta recibida de: /products"
- ❌ NO deberías ver errores rojos

---

## 🐛 PROBLEMAS COMUNES

### Error: "Network Error" o CORS

**Síntoma**: Error al cargar productos

**Solución**:
1. Verifica que backend esté corriendo (`python main.py`)
2. Verifica URL en `.env`: `VITE_API_URL=http://localhost:8000`
3. Sin la `s` en http (no https)

### Error: "Cannot find module '@/shared/types'"

**Síntoma**: TypeScript no encuentra imports con `@/`

**Solución**:
Verifica `tsconfig.json` tiene:
```json
{
  "compilerOptions": {
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]
    }
  }
}
```

### Productos no cargan / Pantalla blanca

**Síntoma**: Página carga pero no muestra productos

**Solución**:
1. Abre DevTools → Console
2. Busca errores rojos
3. Verifica que `useProducts` hook esté importado correctamente
4. Verifica que `ProductsPage` use el hook

### TypeScript muestra errores

**Síntoma**: Líneas rojas en el editor

**Solución**:
1. Verifica que los tipos estén definidos en `shared/types/index.ts`
2. Verifica imports: `import { Product } from '@/shared/types'`
3. Reinicia el editor (a veces ayuda)

---

## 📚 RECURSOS ADICIONALES

### Para Aprender Más

**React Hooks**:
- https://react.dev/reference/react

**TypeScript**:
- https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html

**Axios**:
- https://axios-http.com/docs/intro

**Ant Design Components**:
- https://ant.design/components/overview/

---

## 🎯 PRÓXIMOS PASOS

Después de completar Stage 2:

### Stage 3: Orders & Cart
- Crear carrito de compras
- Checkout flow
- Historial de órdenes

### Stage 4: Authentication
- Login/Register pages
- Protected routes
- User profile

---

## 💡 CONSEJOS

1. **No copies todo de golpe**: Ve paso a paso
2. **Verifica cada paso**: Usa el checklist
3. **Lee los comentarios**: El código tiene explicaciones
4. **Usa DevTools**: Tu mejor amigo para debugging
5. **No tengas miedo**: Si algo falla, revisa el paso anterior

---

## 🆘 ¿NECESITAS AYUDA?

Si te atascas:

1. **Lee el README completo**: Tiene explicaciones detalladas
2. **Revisa el checklist**: ¿Completaste todos los pasos anteriores?
3. **Mira la consola**: Los errores suelen ser claros
4. **Compara tu código**: Con los ejemplos del README

---

**¡Éxito con tu implementación!** 🚀

Recuerda: Programar es normal que tenga errores. Lo importante es leerlos, entenderlos y solucionarlos. ¡Tú puedes!

