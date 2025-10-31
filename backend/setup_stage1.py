"""
Setup Script for Stage 1

Instala dependencias y prepara la base de datos con datos iniciales.
"""
import asyncio
import sys
from decimal import Decimal

# Agregar el directorio raíz al path para importar módulos
sys.path.insert(0, '.')

from src.shared.database import init_db, DatabaseSession
from src.products.infrastructure.db.models import ProductModel


async def seed_initial_data():
    """
    Crea datos iniciales en la base de datos.
    """
    print("\n📦 Seeding initial data...")
    
    initial_products = [
        {
            "name": "Laptop HP Pavilion",
            "price": Decimal("899.99"),
            "stock": 15,
            "category": "Electronics",
            "description": "High performance laptop perfect for work and entertainment. Intel i7, 16GB RAM, 512GB SSD."
        },
        {
            "name": "iPhone 15 Pro",
            "price": Decimal("999.99"),
            "stock": 25,
            "category": "Electronics",
            "description": "Latest iPhone model with advanced camera system and A17 Pro chip."
        },
        {
            "name": "Coffee Maker Deluxe",
            "price": Decimal("159.99"),
            "stock": 30,
            "category": "Home",
            "description": "Premium coffee maker for the perfect morning brew. 12-cup capacity."
        },
        {
            "name": "Running Shoes Pro",
            "price": Decimal("129.99"),
            "stock": 50,
            "category": "Sports",
            "description": "Comfortable running shoes for professional athletes. Lightweight and durable."
        },
        {
            "name": "Wireless Headphones",
            "price": Decimal("79.99"),
            "stock": 40,
            "category": "Electronics",
            "description": "Premium sound quality with active noise cancellation. 30-hour battery life."
        },
        {
            "name": "Smart Watch",
            "price": Decimal("249.99"),
            "stock": 20,
            "category": "Electronics",
            "description": "Track your fitness and stay connected. Heart rate monitor, GPS, waterproof."
        },
        {
            "name": "Yoga Mat Premium",
            "price": Decimal("39.99"),
            "stock": 60,
            "category": "Sports",
            "description": "Extra thick yoga mat with non-slip surface. Includes carrying strap."
        },
        {
            "name": "Blender Pro 3000",
            "price": Decimal("89.99"),
            "stock": 25,
            "category": "Home",
            "description": "Professional blender with multiple speed settings. Perfect for smoothies."
        },
        {
            "name": "Gaming Mouse RGB",
            "price": Decimal("49.99"),
            "stock": 35,
            "category": "Electronics",
            "description": "High-precision gaming mouse with customizable RGB lighting. 16000 DPI."
        },
        {
            "name": "Water Bottle Insulated",
            "price": Decimal("24.99"),
            "stock": 100,
            "category": "Sports",
            "description": "Keep drinks cold for 24h or hot for 12h. BPA-free stainless steel."
        }
    ]
    
    async with DatabaseSession() as session:
        # Verificar si ya existen productos
        from sqlalchemy import select
        result = await session.execute(select(ProductModel))
        existing_products = result.scalars().all()
        
        if existing_products:
            print(f"⚠️  Database already has {len(existing_products)} products. Skipping seed.")
            return
        
        # Crear productos
        for product_data in initial_products:
            product = ProductModel(**product_data)
            session.add(product)
        
        await session.commit()
        print(f"✅ {len(initial_products)} products created successfully!")


async def main():
    """
    Función principal de setup.
    """
    print("=" * 60)
    print("🚀 E-COMMERCE EVOLUTION - STAGE 1 SETUP")
    print("=" * 60)
    
    print("\n📝 Setup Steps:")
    print("1. Initialize database")
    print("2. Create tables")
    print("3. Seed initial data")
    
    try:
        # 1. Inicializar base de datos
        print("\n" + "=" * 60)
        print("STEP 1: Initialize Database")
        print("=" * 60)
        await init_db()
        
        # 2. Seed data
        print("\n" + "=" * 60)
        print("STEP 2: Seed Initial Data")
        print("=" * 60)
        await seed_initial_data()
        
        # 3. Resumen
        print("\n" + "=" * 60)
        print("✅ SETUP COMPLETE!")
        print("=" * 60)
        print("\n🎉 Stage 1 is ready to run!")
        print("\n📚 Next steps:")
        print("1. Start the API: python main.py")
        print("2. Open browser: http://localhost:8000/docs")
        print("3. Test the endpoints")
        print("\n💡 Available endpoints:")
        print("- GET    /products          - List all products")
        print("- GET    /products/{id}     - Get product by ID")
        print("- POST   /products          - Create new product")
        print("- PUT    /products/{id}     - Update product")
        print("- DELETE /products/{id}     - Delete product")
        
    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())






