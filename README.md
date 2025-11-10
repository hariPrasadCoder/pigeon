# Pigeon

AI-powered organizational communication hub that eliminates communication gaps by having employees interact with an AI agent that can answer questions, delegate tasks, manage todos, and book meetings.

## The Problem

In modern organizations:
- You don't know whom to ask or tell something
- Need to wait for manager responses, then wait for another person
- Communication is slow despite having modern tools

## The Solution

Pigeon centralizes all communication through an AI agent that:
- Answers questions directly based on previous public conversations (RAG)
- Asks the right person on your behalf
- Creates and manages todos for you and others
- Automatically books calendar meetings
- Makes all conversations, calendars, and todos public within the organization

## Tech Stack

### Backend
- **Framework**: Python + FastAPI
- **Database**: Supabase (PostgreSQL)
- **Vector Store**: Pinecone
- **AI**: OpenAI API + LangGraph
- **Auth**: Supabase Auth (email/password)

### Frontend
- **Framework**: React + TypeScript + Vite
- **Styling**: Tailwind CSS + shadcn/ui components
- **Routing**: React Router
- **State**: Local state (expandable to Zustand/Redux)
- **API Client**: Axios

## Project Structure

```
pigeon/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── api/
│   │   │   └── endpoints/       # API route handlers
│   │   │       ├── auth.py
│   │   │       ├── organizations.py
│   │   │       ├── chat.py
│   │   │       ├── todos.py
│   │   │       └── calendar.py
│   │   ├── core/                # Core configurations
│   │   │   ├── config.py        # Environment settings
│   │   │   ├── database.py      # Supabase client
│   │   │   └── security.py      # JWT & auth utilities
│   │   ├── models/              # Pydantic models
│   │   │   ├── user.py
│   │   │   ├── organization.py
│   │   │   ├── chat.py
│   │   │   ├── todo.py
│   │   │   └── calendar.py
│   │   ├── services/            # Business logic
│   │   └── ai/                  # LangGraph & RAG
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ui/             # shadcn/ui components
│   │   │   └── Layout.tsx      # Main app layout
│   │   ├── pages/              # Route pages
│   │   │   ├── Login.tsx
│   │   │   ├── Chat.tsx
│   │   │   ├── Todos.tsx
│   │   │   └── Calendar.tsx
│   │   ├── lib/                # Utilities
│   │   │   ├── api.ts          # Axios instance
│   │   │   ├── supabase.ts     # Supabase client
│   │   │   └── utils.ts        # Helper functions
│   │   └── App.tsx             # Router setup
│   ├── package.json
│   └── .env.example
└── DATABASE_SCHEMA.md          # Complete DB schema
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Supabase account
- OpenAI API key
- Pinecone account

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```

5. Fill in your environment variables in `.env`:
   - Supabase credentials
   - OpenAI API key
   - Pinecone credentials
   - Secret key for JWT

6. Set up the database schema in Supabase (see DATABASE_SCHEMA.md)

7. Run the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```

4. Fill in your environment variables in `.env`:
   - API URL (backend URL)
   - Supabase URL and anon key

5. Run the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`

## Database Setup

Follow the instructions in `DATABASE_SCHEMA.md` to:
1. Create all required tables in Supabase
2. Set up indexes for performance
3. Configure Row Level Security (RLS) policies
4. Set up triggers for automatic timestamp updates

## Features

### MVP Features

1. **Authentication & Organizations**
   - Email/password signup and login
   - Create or join organizations
   - Admin approval for new members

2. **AI Chat Interface**
   - Chat with Pigeon AI
   - RAG over previous public conversations
   - AI can delegate tasks by creating todos
   - AI can book meetings on calendars

3. **Todo Management**
   - Create, update, and complete todos
   - Assign todos to yourself or others
   - View todos for all team members (public)
   - AI-created todos with context

4. **Calendar**
   - Create and manage calendar events
   - View calendars for all team members (public)
   - AI can book meetings and check availability
   - Standalone calendar (no external integrations in MVP)

### Public by Default

All features are public within your organization:
- **Conversations**: Everyone can see all AI conversations (powers RAG)
- **Todos**: Everyone can see everyone's todos
- **Calendar**: Everyone can see everyone's calendar

This transparency enables the AI to make better decisions and eliminates information silos.

## Development Status

### Completed
- Backend FastAPI project structure
- Frontend React + TypeScript + Vite setup
- Tailwind CSS + shadcn/ui components
- Database schema design
- Pydantic models for all entities
- API endpoint structure (placeholder implementations)

### In Progress
- Supabase database implementation
- Authentication endpoints
- AI chat with LangGraph
- Pinecone vector store integration

### TODO
- Implement all API endpoints
- Connect frontend to backend
- LangGraph agent with tools
- RAG system for conversations
- Real-time updates (optional)
- Deployment configuration

## API Documentation

Once the backend is running, visit `http://localhost:8000/docs` for interactive API documentation (Swagger UI).

## Contributing

This is an MVP project. Contributions welcome!

## License

MIT

## Why "Pigeon"?

The name is ironic - carrier pigeons were historically slow, but Pigeon aims to make corporate communication fast and efficient!
