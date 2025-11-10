from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from datetime import datetime
from app.models.chat import ChatRequest, ChatResponse, MessageResponse, ConversationResponse
from app.core.database import get_supabase
from app.core.security import get_current_user
from supabase import Client
import openai
import os

router = APIRouter()

# Initialize OpenAI client
openai.api_key = os.getenv("OPENAI_API_KEY")


async def get_user_organization(user_id: str, supabase: Client) -> str:
    """Get user's organization_id from the users table"""
    try:
        result = supabase.table("users").select("organization_id").eq("id", user_id).single().execute()
        if not result.data or not result.data.get("organization_id"):
            raise HTTPException(status_code=400, detail="User must belong to an organization to use chat")
        return result.data["organization_id"]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching user organization: {str(e)}")


async def create_or_get_conversation(
    conversation_id: Optional[str],
    organization_id: str,
    supabase: Client
) -> str:
    """Create a new conversation or validate existing one"""
    try:
        if conversation_id:
            # Verify conversation exists and belongs to the organization
            result = supabase.table("conversations").select("id").eq("id", conversation_id).eq("organization_id", organization_id).single().execute()
            if result.data:
                return conversation_id
            raise HTTPException(status_code=404, detail="Conversation not found")

        # Create new conversation
        new_conversation = supabase.table("conversations").insert({
            "organization_id": organization_id,
            "title": None  # Will be set later based on first message
        }).execute()

        if not new_conversation.data:
            raise HTTPException(status_code=500, detail="Failed to create conversation")

        return new_conversation.data[0]["id"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error managing conversation: {str(e)}")


async def save_message(
    content: str,
    role: str,
    conversation_id: str,
    user_id: str,
    organization_id: str,
    supabase: Client
) -> MessageResponse:
    """Save a message to the database"""
    try:
        message_data = {
            "conversation_id": conversation_id,
            "user_id": user_id,
            "organization_id": organization_id,
            "role": role,
            "content": content,
            "metadata": None
        }

        result = supabase.table("messages").insert(message_data).execute()

        if not result.data:
            raise HTTPException(status_code=500, detail="Failed to save message")

        message = result.data[0]
        return MessageResponse(
            id=message["id"],
            content=message["content"],
            role=message["role"],
            user_id=message["user_id"],
            organization_id=message["organization_id"],
            conversation_id=message["conversation_id"],
            created_at=message["created_at"],
            metadata=message.get("metadata")
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving message: {str(e)}")


async def generate_ai_response(message: str, conversation_id: str, supabase: Client) -> str:
    """Generate AI response using OpenAI"""
    try:
        # Get conversation history for context
        messages_result = supabase.table("messages").select("role, content").eq("conversation_id", conversation_id).order("created_at").execute()

        # Build conversation history for OpenAI
        conversation_history = []
        if messages_result.data:
            for msg in messages_result.data:
                conversation_history.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })

        # Add system message
        system_message = {
            "role": "system",
            "content": "You are Pigeon AI, a helpful assistant for team collaboration. You help users manage their work, schedule meetings, and stay organized. Be concise, friendly, and professional."
        }

        # Call OpenAI API
        response = openai.chat.completions.create(
            model="gpt-4",
            messages=[system_message] + conversation_history,
            temperature=0.7,
            max_tokens=1000
        )

        return response.choices[0].message.content
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating AI response: {str(e)}")


@router.post("/", response_model=ChatResponse)
async def send_message(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Send a message to the AI and get a response"""
    try:
        user_id = current_user["user_id"]

        # Get user's organization
        organization_id = await get_user_organization(user_id, supabase)

        # Create or get conversation
        conversation_id = await create_or_get_conversation(
            request.conversation_id,
            organization_id,
            supabase
        )

        # Save user message
        user_message = await save_message(
            content=request.message,
            role="user",
            conversation_id=conversation_id,
            user_id=user_id,
            organization_id=organization_id,
            supabase=supabase
        )

        # Generate AI response
        ai_content = await generate_ai_response(request.message, conversation_id, supabase)

        # Save AI message
        ai_message = await save_message(
            content=ai_content,
            role="assistant",
            conversation_id=conversation_id,
            user_id=user_id,  # Using user_id for tracking, but role is 'assistant'
            organization_id=organization_id,
            supabase=supabase
        )

        return ChatResponse(
            message=user_message,
            ai_response=ai_message,
            conversation_id=conversation_id
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing message: {str(e)}")


@router.get("/history", response_model=List[ConversationResponse])
async def get_chat_history(
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Get all conversations for the current user's organization"""
    try:
        user_id = current_user["user_id"]

        # Get user's organization
        organization_id = await get_user_organization(user_id, supabase)

        # Get all conversations for the organization
        conversations_result = supabase.table("conversations").select("*").eq("organization_id", organization_id).order("updated_at", desc=True).execute()

        if not conversations_result.data:
            return []

        # Get messages for each conversation
        conversation_responses = []
        for conv in conversations_result.data:
            messages_result = supabase.table("messages").select("*").eq("conversation_id", conv["id"]).order("created_at").execute()

            messages = []
            if messages_result.data:
                for msg in messages_result.data:
                    messages.append(MessageResponse(
                        id=msg["id"],
                        content=msg["content"],
                        role=msg["role"],
                        user_id=msg["user_id"],
                        organization_id=msg["organization_id"],
                        conversation_id=msg["conversation_id"],
                        created_at=msg["created_at"],
                        metadata=msg.get("metadata")
                    ))

            conversation_responses.append(ConversationResponse(
                id=conv["id"],
                organization_id=conv["organization_id"],
                created_at=conv["created_at"],
                messages=messages
            ))

        return conversation_responses
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching chat history: {str(e)}")


@router.get("/conversations/{conversation_id}", response_model=ConversationResponse)
async def get_conversation(
    conversation_id: str,
    current_user: dict = Depends(get_current_user),
    supabase: Client = Depends(get_supabase)
):
    """Get a specific conversation with all messages"""
    try:
        user_id = current_user["user_id"]

        # Get user's organization
        organization_id = await get_user_organization(user_id, supabase)

        # Get conversation
        conversation_result = supabase.table("conversations").select("*").eq("id", conversation_id).eq("organization_id", organization_id).single().execute()

        if not conversation_result.data:
            raise HTTPException(status_code=404, detail="Conversation not found")

        conv = conversation_result.data

        # Get all messages for the conversation
        messages_result = supabase.table("messages").select("*").eq("conversation_id", conversation_id).order("created_at").execute()

        messages = []
        if messages_result.data:
            for msg in messages_result.data:
                messages.append(MessageResponse(
                    id=msg["id"],
                    content=msg["content"],
                    role=msg["role"],
                    user_id=msg["user_id"],
                    organization_id=msg["organization_id"],
                    conversation_id=msg["conversation_id"],
                    created_at=msg["created_at"],
                    metadata=msg.get("metadata")
                ))

        return ConversationResponse(
            id=conv["id"],
            organization_id=conv["organization_id"],
            created_at=conv["created_at"],
            messages=messages
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching conversation: {str(e)}"))
