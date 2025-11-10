from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.models.todo import TodoCreate, TodoUpdate, TodoResponse
from app.core.database import get_supabase
from app.core.security import get_current_user
from supabase import Client

router = APIRouter()


@router.get("/", response_model=List[TodoResponse])
async def get_todos(
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Get all todos for the current user"""
    # TODO: Implement get todos
    pass


@router.post("/", response_model=TodoResponse)
async def create_todo(
    todo_data: TodoCreate,
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Create a new todo"""
    # TODO: Implement create todo
    pass


@router.patch("/{todo_id}", response_model=TodoResponse)
async def update_todo(
    todo_id: str,
    todo_data: TodoUpdate,
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Update a todo"""
    # TODO: Implement update todo
    pass


@router.delete("/{todo_id}")
async def delete_todo(
    todo_id: str,
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Delete a todo"""
    # TODO: Implement delete todo
    pass


@router.get("/user/{user_id}", response_model=List[TodoResponse])
async def get_user_todos(
    user_id: str,
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Get todos for a specific user (public within organization)"""
    # TODO: Implement get user todos
    pass
