"""
Setup Script for Stage 3 - Orders Module

Script para inicializar la base de datos con datos de Stage 3.
Asume que Stage 1 y Stage 2 ya están configurados (productos y usuarios existen).

Ejecutar:
    python setup_stage3.py
"""
import asyncio
from sqlalchemy import select

from src.shared.database import init_db, DatabaseSession
from src.orders.infrastructure.db.models import OrderModel, OrderItemModel
from src.products.infrastructure.db.models import ProductModel
from src.users.infrastructure.db.models import UserModel
from src.orders.domain.models.order import OrderStatus
from decimal import Decimal


async def check_prerequisites():
    """
    Verifica que los productos y usuarios existan.
    """
    print("\n" + "=" * 60)
    print("STEP 0: Verificar Prerequisitos")
    print("=" * 60)
    
    async with DatabaseSession() as session:
        # Verificar productos
        result = await session.execute(select(ProductModel))
        products = result.scalars().all()
        
        if not products or len(products) == 0:
            print("❌ No hay productos en la base de datos")
            print("   Ejecuta primero: python setup_stage1.py")
            return False
        
        print(f"✅ Productos encontrados: {len(products)}")
        
        # Verificar usuarios
        result = await session.execute(select(UserModel))
        users = result.scalars().all()
        
        if not users or len(users) == 0:
            print("❌ No hay usuarios en la base de datos")
            print("   Ejecuta primero: python setup_stage2.py")
            return False
        
        print(f"✅ Usuarios encontrados: {len(users)}")
        
    return True


async def seed_sample_orders():
    """
    Crea órdenes de ejemplo.
    """
    print("\n" + "=" * 60)
    print("STEP 1: Crear Órdenes de Ejemplo")
    print("=" * 60)
    
    async with DatabaseSession() as session:
        # Obtener primer usuario (customer)
        result = await session.execute(
            select(UserModel).where(UserModel.role == "customer").limit(1)
        )
        customer = result.scalar_one_or_none()
        
        if not customer:
            print("❌ No se encontró usuario customer")
            return
        
        # Obtener productos
        result = await session.execute(select(ProductModel).limit(3))
        products = list(result.scalars().all())
        
        if len(products) < 2:
            print("❌ Se necesitan al menos 2 productos")
            return
        
        # Orden 1: Completada
        print(f"\n📦 Creando orden completada para {customer.email}...")
        order1 = OrderModel(
            user_id=customer.id,
            total=Decimal("149.98"),
            status=OrderStatus.COMPLETED
        )
        
        order1.items.append(OrderItemModel(
            product_id=products[0].id,
            quantity=1,
            price=products[0].price,
            product_name=products[0].name
        ))
        
        order1.items.append(OrderItemModel(
            product_id=products[1].id,
            quantity=2,
            price=products[1].price,
            product_name=products[1].name
        ))
        
        session.add(order1)
        print(f"   ✅ Orden 1: ${order1.total} - {order1.status}")
        
        # Orden 2: Pendiente
        print(f"\n📦 Creando orden pendiente para {customer.email}...")
        order2 = OrderModel(
            user_id=customer.id,
            total=products[2].price if len(products) > 2 else Decimal("50.00"),
            status=OrderStatus.PENDING
        )
        
        if len(products) > 2:
            order2.items.append(OrderItemModel(
                product_id=products[2].id,
                quantity=1,
                price=products[2].price,
                product_name=products[2].name
            ))
        
        session.add(order2)
        print(f"   ✅ Orden 2: ${order2.total} - {order2.status}")
        
        # Orden 3: Cancelada
        print(f"\n📦 Creando orden cancelada para {customer.email}...")
        order3 = OrderModel(
            user_id=customer.id,
            total=Decimal("25.99"),
            status=OrderStatus.CANCELLED
        )
        
        order3.items.append(OrderItemModel(
            product_id=products[0].id,
            quantity=1,
            price=Decimal("25.99"),
            product_name=products[0].name
        ))
        
        session.add(order3)
        print(f"   ✅ Orden 3: ${order3.total} - {order3.status}")
        
        await session.commit()
        
        print(f"\n✅ 3 órdenes de ejemplo creadas exitosamente")


async def display_summary():
    """
    Muestra un resumen de los datos en la base de datos.
    """
    print("\n" + "=" * 60)
    print("STAGE 3 SETUP COMPLETADO - RESUMEN")
    print("=" * 60)
    
    async with DatabaseSession() as session:
        # Contar órdenes
        result = await session.execute(select(OrderModel))
        orders = result.unique().scalars().all()
        
        print(f"\n📊 ESTADÍSTICAS:")
        print(f"   - Total de órdenes: {len(orders)}")
        
        # Órdenes por status
        pending = sum(1 for o in orders if o.status == OrderStatus.PENDING)
        completed = sum(1 for o in orders if o.status == OrderStatus.COMPLETED)
        cancelled = sum(1 for o in orders if o.status == OrderStatus.CANCELLED)
        
        print(f"   - Pendientes: {pending}")
        print(f"   - Completadas: {completed}")
        print(f"   - Canceladas: {cancelled}")
        
        # Total de items
        total_items = sum(len(o.items) for o in orders)
        print(f"   - Total de items: {total_items}")
        
        # Revenue
        revenue = sum(o.total for o in orders if o.status == OrderStatus.COMPLETED)
        print(f"   - Revenue (órdenes completadas): ${revenue}")
    
    print("\n" + "=" * 60)
    print("🎉 STAGE 3 BACKEND 100% COMPLETADO")
    print("=" * 60)
    
    print("\n📖 SIGUIENTE PASO:")
    print("   1. Probar los endpoints en http://localhost:8000/docs")
    print("   2. Endpoints disponibles:")
    print("      - POST /orders/ (Crear orden)")
    print("      - GET /orders/ (Listar mis órdenes)")
    print("      - GET /orders/{id} (Obtener orden específica)")
    print("      - PATCH /orders/{id}/status (Actualizar status - admin)")
    print("\n   3. O continuar con el frontend del Cart")
    print("=" * 60 + "\n")


async def main():
    """
    Main setup function.
    """
    print("\n" + "=" * 60)
    print("🚀 E-COMMERCE EVOLUTION - STAGE 3 SETUP")
    print("=" * 60)
    
    print("\n📝 Setup Steps:")
    print("1. Verificar prerequisitos (productos y usuarios)")
    print("2. Crear órdenes de ejemplo")
    print("3. Mostrar resumen")
    
    try:
        # Inicializar BD (crea tablas si no existen)
        print("\n" + "=" * 60)
        print("Inicializando base de datos...")
        print("=" * 60)
        await init_db()
        
        # Verificar prerequisitos
        if not await check_prerequisites():
            print("\n❌ Setup cancelado: faltan prerequisitos")
            return
        
        # Seed datos
        await seed_sample_orders()
        
        # Mostrar resumen
        await display_summary()
        
    except Exception as e:
        print(f"\n❌ Error durante setup: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())

