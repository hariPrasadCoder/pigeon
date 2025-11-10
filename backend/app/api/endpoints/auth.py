from fastapi import APIRouter, HTTPException, Depends
from app.models.user import UserCreate, UserLogin, UserResponse, TokenResponse
from app.core.database import get_supabase
from app.core.security import create_access_token, get_password_hash
from supabase import Client

router = APIRouter()


@router.post("/signup", response_model=TokenResponse)
async def signup(user_data: UserCreate, supabase: Client = Depends(get_supabase)):
    """Register a new user"""
    # TODO: Implement signup logic with Supabase Auth
    pass


@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin, supabase: Client = Depends(get_supabase)):
    """Login user and return access token"""
    # TODO: Implement login logic with Supabase Auth
    pass


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(supabase: Client = Depends(get_supabase)):
    """Get current user information"""
    # TODO: Implement get current user logic
    pass
