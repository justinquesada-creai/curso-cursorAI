"""
Setup Script for Stage 2

Actualiza la base de datos con la tabla users y crea un usuario admin de ejemplo.
"""
import asyncio
import sys

# Agregar el directorio raíz al path
sys.path.insert(0, '.')

from src.shared.database import init_db, DatabaseSession
from src.users.infrastructure.db.models import UserModel
from src.users.infrastructure.auth.jwt_service import JWTAuthService


async def seed_admin_user():
    """
    Crea un usuario administrador de ejemplo.
    """
    print("\n👤 Creating admin user...")
    
    auth_service = JWTAuthService()
    
    # Admin user data
    admin_email = "admin@ecommerce.com"
    admin_password = "admin123"  # En producción, usar password seguro
    admin_full_name = "Admin User"
    
    async with DatabaseSession() as session:
        # Verificar si ya existe un admin
        from sqlalchemy import select
        result = await session.execute(
            select(UserModel).where(UserModel.email == admin_email)
        )
        existing_admin = result.scalar_one_or_none()
        
        if existing_admin:
            print(f"⚠️  Admin user already exists: {admin_email}")
            return
        
        # Crear admin user
        hashed_password = auth_service.hash_password(admin_password)
        
        admin_user = UserModel(
            email=admin_email,
            full_name=admin_full_name,
            hashed_password=hashed_password,
            role="admin",
            is_active=True
        )
        
        session.add(admin_user)
        await session.commit()
        
        print(f"✅ Admin user created!")
        print(f"   Email: {admin_email}")
        print(f"   Password: {admin_password}")
        print(f"   Role: admin")


async def seed_customer_user():
    """
    Crea un usuario cliente de ejemplo.
    """
    print("\n👤 Creating customer user...")
    
    auth_service = JWTAuthService()
    
    # Customer user data
    customer_email = "customer@example.com"
    customer_password = "customer123"
    customer_full_name = "John Doe"
    
    async with DatabaseSession() as session:
        # Verificar si ya existe
        from sqlalchemy import select
        result = await session.execute(
            select(UserModel).where(UserModel.email == customer_email)
        )
        existing_customer = result.scalar_one_or_none()
        
        if existing_customer:
            print(f"⚠️  Customer user already exists: {customer_email}")
            return
        
        # Crear customer user
        hashed_password = auth_service.hash_password(customer_password)
        
        customer_user = UserModel(
            email=customer_email,
            full_name=customer_full_name,
            hashed_password=hashed_password,
            role="customer",
            is_active=True
        )
        
        session.add(customer_user)
        await session.commit()
        
        print(f"✅ Customer user created!")
        print(f"   Email: {customer_email}")
        print(f"   Password: {customer_password}")
        print(f"   Role: customer")


async def main():
    """
    Función principal de setup para Etapa 2.
    """
    print("=" * 60)
    print("🚀 E-COMMERCE EVOLUTION - STAGE 2 SETUP")
    print("=" * 60)
    
    print("\n📝 Setup Steps:")
    print("1. Initialize database (create users table)")
    print("2. Seed admin user")
    print("3. Seed customer user (example)")
    
    try:
        # 1. Inicializar base de datos
        print("\n" + "=" * 60)
        print("STEP 1: Initialize Database")
        print("=" * 60)
        await init_db()
        
        # 2. Seed admin user
        print("\n" + "=" * 60)
        print("STEP 2: Seed Admin User")
        print("=" * 60)
        await seed_admin_user()
        
        # 3. Seed customer user
        print("\n" + "=" * 60)
        print("STEP 3: Seed Customer User")
        print("=" * 60)
        await seed_customer_user()
        
        # 4. Resumen
        print("\n" + "=" * 60)
        print("✅ STAGE 2 SETUP COMPLETE!")
        print("=" * 60)
        print("\n🎉 Backend ready! Users module with JWT implemented.")
        print("\n📚 Test credentials:")
        print("   Admin:")
        print("     - Email: admin@ecommerce.com")
        print("     - Password: admin123")
        print("   ")
        print("   Customer:")
        print("     - Email: customer@example.com")
        print("     - Password: customer123")
        print("\n💡 Next steps:")
        print("1. Start API: python main.py")
        print("2. Test endpoints: http://localhost:8000/docs")
        print("3. Try registration: POST /users/register")
        print("4. Try login: POST /users/login")
        print("5. Get profile: GET /users/profile/{user_id}")
        
    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

