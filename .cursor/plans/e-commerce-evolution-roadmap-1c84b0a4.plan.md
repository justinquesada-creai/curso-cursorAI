<!-- 1c84b0a4-49ce-40bf-983d-99c15b2b409b b289e9ae-b8b8-4280-8a96-dcd7f2e7fb5f -->
# E-commerce Evolution: 5-Stage Transformation Plan

## Current State: 0% - Legacy Monolith

- Backend: SQL injection vulnerabilities in `backend/src/products/api.py`
- Frontend: Hardcoded mock data in `frontend/src/pages/HomePage.tsx`
- No authentication, no orders system, no admin panel

---

## STAGE 1 (Day 1): Clean Architecture & Refactoring - 20% Complete

**Goal**: Refactor Products module from legacy to Clean Architecture

### Backend Refactoring (Products Module)

Transform `backend/src/products/` into Clean Architecture layers:

**Create Domain Layer:**

- `backend/src/products/domain/models/product.py` - Domain entities with business rules
- `backend/src/products/domain/interfaces/repositories.py` - IProductRepository abstract interface

**Create Application Layer:**

- `backend/src/products/application/create_product.py` - CreateProductUseCase
- `backend/src/products/application/get_products.py` - GetProductsUseCase with filters
- `backend/src/products/application/update_product.py` - UpdateProductUseCase
- `backend/src/products/application/delete_product.py` - DeleteProductUseCase

**Create Infrastructure Layer:**

- `backend/src/products/infrastructure/db/repositories/product_repository.py` - SQLAlchemy ORM implementation
- `backend/src/products/infrastructure/api/products.py` - FastAPI endpoints (thin controllers)

**Dependency Injection:**

- `backend/src/products/executions.py` - DI container to wire dependencies

**Remove Legacy Files:**

- Delete old `backend/src/products/api.py`, `database.py` with SQL injection

**Database Migration:**

- Setup SQLAlchemy models with proper constraints
- Use Decimal type for money instead of Float
- Add indexes for performance

**Testing Setup:**

- Create test structure: `backend/tests/products/`
- Unit tests for use cases

---

## STAGE 2 (Day 2): Authentication & Feature-Based Frontend - 40% Complete

**Goal**: New Users module (Backend) + Products feature (Frontend)

### Backend: Users Module (1 hour)

Create complete `backend/src/users/` with Clean Architecture:

**Domain Layer:**

- `domain/models/user.py` - User entity with email validation
- `domain/interfaces/repositories.py` - IUserRepository
- `domain/interfaces/auth_service.py` - IAuthService for JWT

**Application Layer:**

- `application/register_user.py` - RegisterUserUseCase with password hashing
- `application/login_user.py` - LoginUserUseCase returns JWT token
- `application/get_profile.py` - GetUserProfileUseCase

**Infrastructure Layer:**

- `infrastructure/db/repositories/user_repository.py` - SQLAlchemy implementation
- `infrastructure/auth/jwt_service.py` - JWT encoding/decoding
- `infrastructure/api/users.py` - Registration, login, profile endpoints

**Security:**

- Install `passlib[bcrypt]` for password hashing
- Install `python-jose[cryptography]` for JWT
- Add SECRET_KEY to `backend/src/shared/config.py`

### Frontend: Feature-Based Architecture (1 hour)

Transform from monolithic to feature-based structure:

**Create Products Feature:**

- `frontend/src/features/Products/components/ProductCard.tsx` - Reusable card component
- `frontend/src/features/Products/components/ProductsList.tsx` - List with filters
- `frontend/src/features/Products/pages/ProductsPage.tsx` - Main products page
- `frontend/src/features/Products/pages/ProductDetailPage.tsx` - Single product view
- `frontend/src/features/Products/hooks/useProducts.ts` - Custom hook for API calls
- `frontend/src/features/Products/types/index.ts` - Product types

**Setup API Integration:**

- Update `frontend/src/shared/services/apiClient.ts` - Axios instance with interceptors
- Connect ProductsList to real backend API
- Implement loading states, error handling

**Routing:**

- Update `App.tsx` with new routes: `/products`, `/products/:id`

**Cleanup:**

- Remove hardcoded mockProducts from HomePage.tsx
- Update HomePage to showcase new feature structure

---

## STAGE 3 (Day 3): Business Logic & State Management - 60% Complete

**Goal**: Complete Orders system with Cart functionality

### Backend: Orders Module (1 hour)

Create `backend/src/orders/` with Clean Architecture:

**Domain Layer:**

- `domain/models/order.py` - Order entity with status workflow (pending/completed/cancelled)
- `domain/models/order_item.py` - OrderItem entity linking orders to products
- `domain/interfaces/repositories.py` - IOrderRepository

**Application Layer:**

- `application/create_order.py` - CreateOrderUseCase with stock validation
- `application/get_user_orders.py` - GetUserOrdersUseCase
- `application/update_order_status.py` - UpdateOrderStatusUseCase (admin only)

**Infrastructure Layer:**

- `infrastructure/db/repositories/order_repository.py` - Order persistence
- `infrastructure/api/orders.py` - Order endpoints with authentication

**Business Rules:**

- Validate stock availability before creating order
- Update product stock after order creation
- Transaction management (rollback if stock insufficient)

### Frontend: Orders & Cart (1 hour)

**Create Cart Context:**

- `frontend/src/features/Orders/context/CartContext.tsx` - Cart state with Context API
- `frontend/src/features/Orders/context/CartProvider.tsx` - Provider with localStorage persistence

**Cart Components:**

- `frontend/src/features/Orders/components/Cart.tsx` - Cart sidebar/modal
- `frontend/src/features/Orders/components/CartItem.tsx` - Individual cart item
- `frontend/src/features/Orders/pages/CheckoutPage.tsx` - Checkout form

**Orders Components:**

- `frontend/src/features/Orders/pages/OrdersPage.tsx` - User order history
- `frontend/src/features/Orders/components/OrderCard.tsx` - Single order display

**Integration:**

- Add cart actions to ProductCard: "Add to Cart" button
- Cart icon in header with item count
- Checkout flow: Cart → Checkout Form → Order Confirmation

---

## STAGE 4 (Day 4): Security & Authorization - 80% Complete

**Goal**: End-to-end authentication with protected routes

### Backend: Authentication Middleware (1 hour)

**Middleware Implementation:**

- `backend/src/shared/middleware/auth_middleware.py` - JWT verification middleware
- `backend/src/shared/middleware/role_middleware.py` - Role-based access control

**User Roles:**

- Add `role` field to User model (customer/admin)
- Update registration to default to 'customer'
- Create admin user seeder

**Protected Endpoints:**

- Apply auth middleware to Orders endpoints
- Apply auth middleware to Products POST/PUT/DELETE
- Admin-only endpoints for managing products/orders

**Token Management:**

- Implement refresh token mechanism
- Add token expiry configuration
- Logout endpoint to invalidate tokens (optional with JWT)

### Frontend: Auth Feature (1 hour)

**Create Auth Feature:**

- `frontend/src/features/Auth/pages/LoginPage.tsx` - Login form with validation
- `frontend/src/features/Auth/pages/RegisterPage.tsx` - Registration form
- `frontend/src/features/Auth/context/AuthContext.tsx` - Auth state management
- `frontend/src/features/Auth/hooks/useAuth.ts` - Custom auth hook

**Protected Routes:**

- Create `ProtectedRoute.tsx` component wrapper
- Redirect to login if not authenticated
- Store JWT in localStorage/sessionStorage

**User Profile:**

- `frontend/src/features/Auth/pages/ProfilePage.tsx` - User profile with order history
- Edit profile functionality
- Change password option

**API Integration:**

- Add JWT token to axios interceptors
- Handle 401 unauthorized responses (redirect to login)
- Auto-refresh expired tokens

**Routing Updates:**

- Add `/login`, `/register`, `/profile` routes
- Protect `/checkout`, `/orders`, `/profile` routes

---

## STAGE 5 (Day 5): Admin Patterns & Production Ready - 100% Complete

**Goal**: Admin panel + final polish for production

### Backend: Admin Endpoints (1 hour)

**Admin APIs:**

- `backend/src/products/infrastructure/api/admin.py` - Bulk product operations
- `backend/src/orders/infrastructure/api/admin.py` - Order management, status updates
- `backend/src/users/infrastructure/api/admin.py` - User management

**Dashboard Statistics:**

- `backend/src/shared/api/dashboard.py` - Aggregated metrics endpoint:
  - Total revenue
  - Total orders (by status)
  - Total products
  - Total users
  - Recent orders

**Bulk Operations:**

- Bulk update product prices
- Bulk update product stock
- Export orders to CSV

### Frontend: Admin Feature (1 hour)

**Admin Dashboard:**

- `frontend/src/features/Admin/pages/DashboardPage.tsx` - Metrics overview with charts
- `frontend/src/features/Admin/pages/ProductsManagementPage.tsx` - Products CRUD table
- `frontend/src/features/Admin/pages/OrdersManagementPage.tsx` - Orders management table
- `frontend/src/features/Admin/components/StatsCards.tsx` - Metric cards

**Admin Components:**

- `frontend/src/features/Admin/components/ProductTable.tsx` - Editable product table
- `frontend/src/features/Admin/components/OrderTable.tsx` - Order status management
- `frontend/src/features/Admin/components/ProductForm.tsx` - Create/edit product modal

**Role-Based UI:**

- Show/hide admin menu based on user role
- Restrict access to admin routes
- Admin navigation in header/sidebar

**Final Polish:**

- Add loading skeletons to all pages
- Implement error boundaries for graceful failures
- Add toast notifications for user feedback (success/error)
- Responsive design fixes for mobile
- Add 404 Not Found page
- Polish UI/UX consistency (colors, spacing, typography)

**Production Preparation:**

- Environment variables for frontend (.env)
- Build optimization for production
- Add favicon and meta tags
- Update README with setup instructions

---

## Final Architecture

### Backend Structure:

```
backend/src/
├── products/
│   ├── application/         # Use cases
│   ├── domain/              # Business logic
│   └── infrastructure/      # API + DB
├── users/
│   ├── application/
│   ├── domain/
│   └── infrastructure/
├── orders/
│   ├── application/
│   ├── domain/
│   └── infrastructure/
└── shared/
    ├── middleware/          # Auth, CORS, logging
    ├── database/            # DB connection
    └── api/                 # Dashboard endpoints
```

### Frontend Structure:

```
frontend/src/
├── features/
│   ├── Products/            # Product catalog
│   ├── Orders/              # Cart + Orders
│   ├── Auth/                # Login/Register
│   └── Admin/               # Admin panel
├── shared/
│   ├── components/          # Reusable components
│   ├── hooks/               # Custom hooks
│   └── services/            # API client
└── App.tsx                  # Root with routing
```

### Key Technologies:

- **Backend**: FastAPI, SQLAlchemy, JWT, Pydantic V2, SQLite
- **Frontend**: React 18, TypeScript, Ant Design, React Router, Context API, Axios
- **Testing**: Pytest (backend), Jest + React Testing Library (frontend)

---

## Success Metrics

- **Stage 1**: 0 SQL injections, Clean Architecture implemented
- **Stage 2**: API integration working, feature-based frontend
- **Stage 3**: Full cart + checkout flow functional
- **Stage 4**: Secure authentication end-to-end
- **Stage 5**: Admin panel operational, production-ready

### To-dos

- [ ] Refactor Products module to Clean Architecture (domain, application, infrastructure layers)
- [ ] Implement Dependency Injection container and remove legacy files
- [ ] Create Users module with JWT authentication (register, login, profile)
- [ ] Build Products feature (components, pages, API integration) with feature-based architecture
- [ ] Create Orders module with business logic (stock validation, transactions)
- [ ] Implement Cart with Context API and Checkout flow
- [ ] Add authentication middleware and role-based access control to backend
- [ ] Build Auth feature (Login, Register, Profile) with protected routes
- [ ] Create admin endpoints (dashboard stats, bulk operations, management APIs)
- [ ] Build Admin panel (dashboard, products/orders management) and final polish