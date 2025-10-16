# Student Registration System - Architecture Diagram

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         STUDENT REGISTRATION SYSTEM                      │
└─────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────┐
│                              USER INTERFACES                               │
├───────────────────────────────────────────────────────────────────────────┤
│                                                                            │
│  ┌──────────────────────┐        ┌──────────────────────┐               │
│  │   AI CHATBOT         │        │   DIRECT API         │               │
│  │   (chatbot.py)       │        │   CLIENTS            │               │
│  │                      │        │                      │               │
│  │  - Natural Language  │        │  - Postman           │               │
│  │  - User friendly     │        │  - curl              │               │
│  │  - Conversational    │        │  - Web Browser       │               │
│  └──────────┬───────────┘        └──────────┬───────────┘               │
│             │                               │                            │
└─────────────┼───────────────────────────────┼────────────────────────────┘
              │                               │
              │ Uses OpenRouter AI            │ HTTP Requests
              │ (Gemini 2.0)                  │
              ▼                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           AI LAYER (Optional)                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│         ┌───────────────────────────────────────────┐                   │
│         │     OpenRouter AI API                      │                   │
│         │     (https://openrouter.ai)                │                   │
│         │                                            │                   │
│         │  Model: google/gemini-2.0-flash-exp:free  │                   │
│         │  - Extracts student information            │                   │
│         │  - Understands natural language            │                   │
│         │  - Returns structured JSON                 │                   │
│         └───────────────────────────────────────────┘                   │
│                                                                           │
└───────────────────────────────────┬───────────────────────────────────────┘
                                    │ JSON Response
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          BACKEND API SERVER                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    FastAPI Server (backend.py)                   │   │
│  │                    http://localhost:8000                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                   │   │
│  │  REST API Endpoints:                                            │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │  GET  /                    → Root endpoint              │    │   │
│  │  │  GET  /students            → List all students          │    │   │
│  │  │  GET  /students/{id}       → Get specific student       │    │   │
│  │  │  POST /students            → Register new student       │    │   │
│  │  │  DELETE /students/{id}     → Delete student             │    │   │
│  │  │  GET  /docs                → API Documentation (Swagger)│    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                   │   │
│  │  Features:                                                        │   │
│  │  ✓ Data validation (Pydantic models)                            │   │
│  │  ✓ Duplicate email detection                                    │   │
│  │  ✓ Auto-generated API documentation                             │   │
│  │  ✓ RESTful design                                               │   │
│  │                                                                   │   │
│  └───────────────────────────┬───────────────────────────────────────┘   │
│                              │                                           │
└──────────────────────────────┼───────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          DATA STORAGE LAYER                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │              In-Memory Database (students_db)                    │   │
│  │              Dictionary: {student_id: Student}                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                   │   │
│  │  Student Model:                                                  │   │
│  │  {                                                               │   │
│  │    "id": 1,                                                      │   │
│  │    "nom": "Doe",              # Last name                        │   │
│  │    "prenom": "John",          # First name                       │   │
│  │    "email": "john@example.com",                                  │   │
│  │    "mdp": "1234",             # Password                         │   │
│  │    "role": "student",                                            │   │
│  │    "phone": "123456",                                            │   │
│  │    "bio": "loves AI",                                            │   │
│  │    "specialite": "Computer Science",                             │   │
│  │    "ville": "Tunis"           # City                             │   │
│  │  }                                                               │   │
│  │                                                                   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                           │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                         MCP SERVER (Alternative)                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │            MCP Server (mcp_server.py)                            │   │
│  │            Model Context Protocol Interface                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                   │   │
│  │  Exposed MCP Tools:                                              │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │  1. list_students()                                     │    │   │
│  │  │     → Returns all registered students                  │    │   │
│  │  │                                                          │    │   │
│  │  │  2. get_student(student_id: int)                       │    │   │
│  │  │     → Returns specific student by ID                   │    │   │
│  │  │                                                          │    │   │
│  │  │  3. register_student_tool(...)                         │    │   │
│  │  │     → Registers new student with validation            │    │   │
│  │  │     → Requires: nom, prenom, email, mdp, role,         │    │   │
│  │  │                 phone, bio, specialite, ville          │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                   │   │
│  │  ↕️  Communicates with Backend API via HTTP                      │   │
│  │                                                                   │   │
│  └───────────────────────────┬───────────────────────────────────────┘   │
│                              │                                           │
│                              │ Can be used by:                           │
│                              │ - VS Code Copilot                         │
│                              │ - Other MCP clients                       │
│                              │ - AI assistants                           │
│                              │                                           │
└──────────────────────────────┴───────────────────────────────────────────┘
```

## 🔄 Data Flow Diagrams

### Flow 1: Register Student via Chatbot

```
┌──────────┐
│  User    │
└────┬─────┘
     │
     │ "Register student John Doe, email john@example.com..."
     │
     ▼
┌─────────────────┐
│   Chatbot       │
│  (chatbot.py)   │
└────┬────────────┘
     │
     │ 1. Send message to OpenRouter AI
     │
     ▼
┌──────────────────┐
│  OpenRouter AI   │
│  (Gemini 2.0)    │
└────┬─────────────┘
     │
     │ 2. Extract student info and return JSON:
     │    {
     │      "nom": "Doe",
     │      "prenom": "John",
     │      "email": "john@example.com",
     │      "mdp": "1234",
     │      ...
     │    }
     │
     ▼
┌─────────────────┐
│   Chatbot       │
│  Receives JSON  │
└────┬────────────┘
     │
     │ 3. POST request to backend
     │    POST http://localhost:8000/students
     │
     ▼
┌─────────────────────┐
│  FastAPI Backend    │
│   (backend.py)      │
│                     │
│  - Validates data   │
│  - Checks duplicate │
│  - Assigns ID       │
│  - Saves to DB      │
└────┬────────────────┘
     │
     │ 4. Returns success response
     │    {
     │      "id": 1,
     │      "nom": "Doe",
     │      "prenom": "John",
     │      ...
     │    }
     │
     ▼
┌─────────────────┐
│   Chatbot       │
│  Formats reply  │
└────┬────────────┘
     │
     │ 5. "✅ Success! Student John Doe registered with ID 1!"
     │
     ▼
┌──────────┐
│  User    │
└──────────┘
```

### Flow 2: List Students via MCP Server

```
┌──────────────────┐
│   MCP Client     │
│  (VS Code, etc)  │
└────┬─────────────┘
     │
     │ 1. Call MCP tool: list_students()
     │
     ▼
┌─────────────────────┐
│   MCP Server        │
│  (mcp_server.py)    │
└────┬────────────────┘
     │
     │ 2. GET http://localhost:8000/students
     │
     ▼
┌─────────────────────┐
│  FastAPI Backend    │
│   (backend.py)      │
│                     │
│  - Query database   │
│  - Return students  │
└────┬────────────────┘
     │
     │ 3. Returns JSON array of students
     │
     ▼
┌─────────────────────┐
│   MCP Server        │
│  Formats response   │
└────┬────────────────┘
     │
     │ 4. Returns formatted list
     │
     ▼
┌──────────────────┐
│   MCP Client     │
│  Displays result │
└──────────────────┘
```

### Flow 3: Direct API Access

```
┌──────────────┐
│  API Client  │
│  (Browser,   │
│   Postman)   │
└────┬─────────┘
     │
     │ GET http://localhost:8000/docs
     │ (or any endpoint)
     │
     ▼
┌─────────────────────┐
│  FastAPI Backend    │
│   (backend.py)      │
│                     │
│  - Process request  │
│  - Return response  │
└────┬────────────────┘
     │
     │ JSON Response
     │
     ▼
┌──────────────┐
│  API Client  │
└──────────────┘
```

## 📊 Component Relationships

```
┌───────────────────────────────────────────────────────────────┐
│                    COMPONENT RELATIONSHIPS                     │
└───────────────────────────────────────────────────────────────┘

        chatbot.py ────────────┐
             │                 │
             │                 │ Both communicate with
             │                 │ FastAPI Backend
             │                 │
        mcp_server.py ─────────┤
                               │
                               │ HTTP REST API
                               │
                               ▼
                        ┌──────────────┐
                        │  backend.py  │◄───── Direct API Access
                        │  (FastAPI)   │       (Browser, Postman)
                        └──────┬───────┘
                               │
                               │ Stores/Retrieves
                               │
                               ▼
                        ┌──────────────┐
                        │ students_db  │
                        │ (In-Memory)  │
                        └──────────────┘

External Services:
    
    chatbot.py ────────► OpenRouter AI
                         (Gemini 2.0)
                         - NLP Processing
                         - JSON Extraction
```

## 🔗 Integration Points

| Component | Connects To | Protocol | Purpose |
|-----------|-------------|----------|---------|
| **chatbot.py** | OpenRouter AI | HTTPS | Natural language understanding |
| **chatbot.py** | backend.py | HTTP | Register/list/get students |
| **mcp_server.py** | backend.py | HTTP | Expose tools to MCP clients |
| **Direct Clients** | backend.py | HTTP | Direct API access |
| **backend.py** | students_db | In-memory | Data persistence |

## 🎯 Key Features

### Chatbot (chatbot.py)
- ✅ Natural language processing
- ✅ Conversational interface
- ✅ AI-powered information extraction
- ✅ Error handling with timeouts

### MCP Server (mcp_server.py)
- ✅ Model Context Protocol interface
- ✅ Three exposed tools
- ✅ Formatted responses
- ✅ VS Code integration ready

### Backend (backend.py)
- ✅ RESTful API design
- ✅ Data validation
- ✅ Duplicate prevention
- ✅ Auto-generated documentation

## 🚀 Deployment Architecture

```
Development:
    Terminal 1: python backend.py     (Port 8000)
    Terminal 2: python chatbot.py     (Interactive)
    Terminal 3: python mcp_server.py  (Optional, STDIO)

Production (Recommended):
    - FastAPI with Gunicorn/Uvicorn
    - PostgreSQL/MongoDB for persistence
    - Redis for caching
    - Docker containers
    - Load balancer
```

## 📝 Notes

1. **Current Setup**: In-memory database (data lost on restart)
2. **MCP vs Chatbot**: Two different interfaces to same backend
3. **OpenRouter AI**: External service, requires API key
4. **Scalability**: Can easily add more interfaces (Web UI, Mobile app)
