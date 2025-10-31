# 🚀 ETAPA 1: QUICK START GUIDE

## Instalación y Setup

### 1. Instalar Dependencias

```bash
cd backend

# Activar entorno virtual (si existe)
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Inicializar Base de Datos y Seed Data

```bash
python setup_stage1.py
```

Este script:
- ✅ Crea las tablas de la base de datos (SQLAlchemy)
- ✅ Inserta 10 productos de ejemplo
- ✅ Verifica que todo esté listo

### 3. Ejecutar la API

```bash
# Opción 1: Usando el script principal
python main.py

# Opción 2: Usando uvicorn directamente
uvicorn main:app --reload --port 8000
```

### 4. Verificar que Funciona

Abre tu navegador en:

**📚 Documentación interactiva (Swagger UI):**
```
http://localhost:8000/docs
```

**📘 Documentación alternativa (ReDoc):**
```
http://localhost:8000/redoc
```

**✅ Health Check:**
```
http://localhost:8000/health
```

---

## Pruebas Rápidas

### GET - Listar Productos
```bash
curl http://localhost:8000/products
```

### GET - Obtener Producto por ID
```bash
curl http://localhost:8000/products/1
```

### POST - Crear Producto
```bash
curl -X POST http://localhost:8000/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Nuevo Producto",
    "price": 99.99,
    "stock": 10,
    "category": "Test",
    "description": "Producto de prueba"
  }'
```

### PUT - Actualizar Producto
```bash
curl -X PUT http://localhost:8000/products/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Producto Actualizado",
    "price": 89.99
  }'
```

### DELETE - Eliminar Producto (Soft Delete)
```bash
curl -X DELETE http://localhost:8000/products/1
```

---

## Filtros Disponibles

### Buscar por Nombre
```bash
curl "http://localhost:8000/products?search=laptop"
```

### Filtrar por Categoría
```bash
curl "http://localhost:8000/products?category=Electronics"
```

### Filtrar por Rango de Precio
```bash
curl "http://localhost:8000/products?min_price=50&max_price=200"
```

### Paginación
```bash
curl "http://localhost:8000/products?skip=0&limit=5"
```

### Combinar Filtros
```bash
curl "http://localhost:8000/products?category=Electronics&min_price=100&search=phone&limit=10"
```

---

## Estructura del Proyecto

```
backend/
├── src/
│   ├── products/                    # 🎯 Módulo Products (Clean Architecture)
│   │   ├── domain/                  # Entidades y reglas de negocio
│   │   │   ├── models/
│   │   │   │   └── product.py       # Entidad Product
│   │   │   └── interfaces/
│   │   │       └── repositories.py  # IProductRepository
│   │   ├── application/             # Casos de uso
│   │   │   ├── create_product.py
│   │   │   ├── get_products.py
│   │   │   ├── get_product_by_id.py
│   │   │   ├── update_product.py
│   │   │   └── delete_product.py
│   │   ├── infrastructure/          # Implementaciones técnicas
│   │   │   ├── db/
│   │   │   │   ├── models.py        # SQLAlchemy models
│   │   │   │   └── repositories/
│   │   │   │       └── product_repository.py
│   │   │   └── api/
│   │   │       ├── products.py      # FastAPI endpoints
│   │   │       ├── schemas.py       # Pydantic schemas
│   │   │       └── dependencies.py  # DI setup
│   │   └── executions.py            # DI Container
│   └── shared/
│       ├── database.py              # SQLAlchemy async config
│       └── config.py
├── main.py                          # FastAPI app
├── setup_stage1.py                  # Setup script
├── requirements.txt
└── ecommerce.db                     # SQLite database (se crea automáticamente)
```

---

## Verificaciones de Calidad

### ✅ Seguridad
- **No SQL Injection**: SQLAlchemy ORM usa prepared statements automáticamente
- **Validación de inputs**: Pydantic valida todos los datos de entrada
- **Decimal para dinero**: Precisión exacta en cálculos monetarios

### ✅ Arquitectura
- **Clean Architecture**: Separación en capas (Domain, Application, Infrastructure)
- **SOLID Principles**: Código mantenible y extensible
- **Dependency Injection**: Fácil testing y cambio de implementaciones
- **Repository Pattern**: Abstracción del acceso a datos

### ✅ Funcionalidad
Todos los endpoints están funcionando:
- ✅ GET /products - Lista con filtros
- ✅ GET /products/{id} - Obtener por ID
- ✅ POST /products - Crear producto
- ✅ PUT /products/{id} - Actualizar producto
- ✅ DELETE /products/{id} - Soft delete

---

## Troubleshooting

### Error: "No module named 'aiosqlite'"
```bash
pip install aiosqlite
```

### Error: "No module named 'sqlalchemy'"
```bash
pip install sqlalchemy[asyncio]
```

### Error: Database locked
- Asegúrate de que no haya otra instancia corriendo
- Cierra cualquier conexión abierta a `ecommerce.db`
- Reinicia el servidor

### Resetear Base de Datos
Si necesitas empezar de cero:
```bash
# Eliminar archivo de base de datos
rm ecommerce.db  # Linux/Mac
del ecommerce.db  # Windows

# Volver a ejecutar setup
python setup_stage1.py
```

---

## 📚 Documentación Completa

Lee el README completo de la Etapa 1:
```
docs/stages/STAGE-1-README.md
```

---

## 🎯 Próximo Paso: ETAPA 2

Una vez que hayas probado todos los endpoints y estés familiarizado con la estructura:

**Etapa 2**: Authentication & Feature-Based Frontend
- Backend: Módulo Users con JWT
- Frontend: Feature-based architecture con React

---

**¡Felicitaciones por completar la Etapa 1!** 🎉

Has transformado código legacy con vulnerabilidades en una aplicación con:
- ✅ Clean Architecture
- ✅ 0 SQL Injections
- ✅ SOLID Principles
- ✅ Código mantenible y testeable






