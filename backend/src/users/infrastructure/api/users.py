"""
FastAPI Endpoints for Users

Endpoints para registro, login y perfil de usuarios.
"""
from fastapi import APIRouter, HTTPException, Depends, status

from src.users.application.register_user import RegisterUserUseCase
from src.users.application.login_user import LoginUserUseCase
from src.users.application.get_user_profile import GetUserProfileUseCase
from .schemas import (
    UserRegisterSchema,
    UserLoginSchema,
    UserResponseSchema,
    TokenResponseSchema,
    MessageResponseSchema
)
from .dependencies import (
    get_register_user_use_case,
    get_login_user_use_case,
    get_get_user_profile_use_case
)


router = APIRouter(prefix="/users", tags=["Users"])


@router.post(
    "/register",
    response_model=UserResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Create a new user account"
)
async def register(
    user_data: UserRegisterSchema,
    use_case: RegisterUserUseCase = Depends(get_register_user_use_case)
):
    """
    Register a new user.
    
    - **email**: Valid email address (unique)
    - **password**: At least 6 characters
    - **full_name**: Full name (minimum 2 characters)
    
    Returns the created user (without password).
    """
    try:
        user = await use_case.execute(
            email=user_data.email,
            password=user_data.password,
            full_name=user_data.full_name
        )
        
        return UserResponseSchema.model_validate(user)
        
    except ValueError as e:
        # Email already registered or validation error
        if "already registered" in str(e).lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.post(
    "/login",
    response_model=TokenResponseSchema,
    summary="Login user",
    description="Authenticate user and return JWT token"
)
async def login(
    credentials: UserLoginSchema,
    use_case: LoginUserUseCase = Depends(get_login_user_use_case)
):
    """
    Login user with email and password.
    
    - **email**: User's email
    - **password**: User's password
    
    Returns:
    - **access_token**: JWT token for authentication
    - **token_type**: Token type (bearer)
    - **user**: User information (without password)
    """
    try:
        user, access_token = await use_case.execute(
            email=credentials.email,
            password=credentials.password
        )
        
        return TokenResponseSchema(
            access_token=access_token,
            token_type="bearer",
            user=UserResponseSchema.model_validate(user)
        )
        
    except ValueError as e:
        # Invalid credentials or inactive account
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"}
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.get(
    "/profile/{user_id}",
    response_model=UserResponseSchema,
    summary="Get user profile",
    description="Retrieve user profile by ID"
)
async def get_profile(
    user_id: int,
    use_case: GetUserProfileUseCase = Depends(get_get_user_profile_use_case)
):
    """
    Get user profile by ID.
    
    - **user_id**: ID of the user
    
    TODO Stage 4: Add authentication middleware to protect this endpoint
    TODO Stage 4: Only allow users to view their own profile (or admins to view any)
    """
    try:
        user = await use_case.execute(user_id)
        
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with ID {user_id} not found"
            )
        
        return UserResponseSchema.model_validate(user)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

