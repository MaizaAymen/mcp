"""
Visual Diagram Generator - Creates a simple visual representation
Run this to generate a visual diagram of the system architecture
"""

def print_architecture():
    """Print a visual ASCII diagram of the system"""
    
    diagram = """
╔═══════════════════════════════════════════════════════════════════════╗
║              STUDENT REGISTRATION SYSTEM ARCHITECTURE                  ║
╚═══════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────────┐
│                              👤 USER LAYER                               │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
            ┌───────────────────────┼───────────────────────┐
            │                       │                       │
            ▼                       ▼                       ▼
    ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
    │ 🤖 Chatbot   │      │ 🔧 MCP       │      │ 🌐 Direct    │
    │   chatbot.py │      │   mcp_server │      │   API Client │
    │              │      │              │      │              │
    │ • Natural    │      │ • list_      │      │ • Browser    │
    │   Language   │      │   students() │      │ • Postman    │
    │ • Friendly   │      │ • get_       │      │ • curl       │
    │              │      │   student()  │      │              │
    └──────┬───────┘      └──────┬───────┘      └──────┬───────┘
           │                     │                     │
           │ Uses AI             │ MCP Protocol        │ HTTP
           ▼                     │                     │
    ┌──────────────┐             │                     │
    │ 🧠 OpenRouter│             │                     │
    │    AI        │             │                     │
    │  (Gemini 2.0)│             │                     │
    │              │             │                     │
    │ • Extract    │             │                     │
    │   Student    │             │                     │
    │   Info       │             │                     │
    └──────┬───────┘             │                     │
           │                     │                     │
           │ Returns JSON        │                     │
           └─────────┬───────────┴─────────────────────┘
                     │
                     │ HTTP Requests
                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        🖥️  BACKEND API LAYER                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│                      FastAPI Server (backend.py)                         │
│                      http://localhost:8000                               │
│                                                                           │
│  📋 Endpoints:                          🔒 Features:                    │
│  ┌────────────────────────────┐         • Data Validation               │
│  │ GET  /                     │         • Email Uniqueness              │
│  │ GET  /students             │         • Auto ID Assignment            │
│  │ GET  /students/{id}        │         • Error Handling                │
│  │ POST /students             │         • API Documentation             │
│  │ DELETE /students/{id}      │                                         │
│  │ GET  /docs                 │                                         │
│  └────────────────────────────┘                                         │
│                                                                           │
└───────────────────────────────┬───────────────────────────────────────────┘
                                │
                                │ Reads/Writes
                                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        💾 DATA STORAGE LAYER                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│                    In-Memory Database (students_db)                      │
│                    Python Dictionary Storage                             │
│                                                                           │
│  📝 Student Structure:                                                   │
│  {                                                                       │
│    id: int,              # Unique identifier                            │
│    nom: string,          # Last name                                    │
│    prenom: string,       # First name                                   │
│    email: string,        # Unique email                                 │
│    mdp: string,          # Password                                     │
│    role: string,         # Role (student/admin)                         │
│    phone: string,        # Phone number                                 │
│    bio: string,          # Biography                                    │
│    specialite: string,   # Major/Specialization                         │
│    ville: string         # City                                         │
│  }                                                                       │
│                                                                           │
└─────────────────────────────────────────────────────────────────────────┘

╔═══════════════════════════════════════════════════════════════════════╗
║                         🔄 DATA FLOW EXAMPLE                            ║
╚═══════════════════════════════════════════════════════════════════════╝

User Types: "Register student John Doe, email john@example.com, 
             password 1234, role student..."

    │
    ▼
[Chatbot] → Sends to OpenRouter AI
    │
    ▼
[AI] → Returns: {"nom":"Doe", "prenom":"John", "email":"john@example.com"...}
    │
    ▼
[Chatbot] → POST http://localhost:8000/students with JSON data
    │
    ▼
[Backend] → Validates data
          → Checks for duplicate email
          → Assigns ID (e.g., ID=1)
          → Saves to students_db
    │
    ▼
[Backend] → Returns: {"id":1, "nom":"Doe", "prenom":"John"...}
    │
    ▼
[Chatbot] → Displays: "✅ Success! Student John Doe registered with ID 1!"
    │
    ▼
User sees success message

╔═══════════════════════════════════════════════════════════════════════╗
║                      📊 TECHNOLOGY STACK                                ║
╚═══════════════════════════════════════════════════════════════════════╝

Frontend/Interface:
    • Python (Chatbot)
    • MCP Protocol (mcp_server.py)
    • Any HTTP Client (Browser, Postman)

AI Layer:
    • OpenRouter AI API
    • Google Gemini 2.0 Flash

Backend:
    • FastAPI (Python web framework)
    • Uvicorn (ASGI server)
    • Pydantic (Data validation)

Data Storage:
    • Python Dictionary (In-Memory)
    • Future: PostgreSQL/MongoDB

External APIs:
    • OpenRouter (https://openrouter.ai)

╔═══════════════════════════════════════════════════════════════════════╗
║                      🔗 CONNECTION SUMMARY                              ║
╚═══════════════════════════════════════════════════════════════════════╝

chatbot.py ──(HTTPS)──> OpenRouter AI
           ──(HTTP)───> backend.py

mcp_server.py ──(HTTP)──> backend.py

Direct Clients ──(HTTP)──> backend.py

backend.py ──(In-Memory)──> students_db

╔═══════════════════════════════════════════════════════════════════════╗
║                    🚀 HOW TO RUN THE SYSTEM                             ║
╚═══════════════════════════════════════════════════════════════════════╝

Terminal 1:
    cd c:\\Users\\aymen\\Desktop\\mcp2
    python backend.py
    → Starts backend at http://localhost:8000

Terminal 2 (Option A - Chatbot):
    cd c:\\Users\\aymen\\Desktop\\mcp2
    python chatbot.py
    → Interactive AI chatbot

Terminal 2 (Option B - MCP Server):
    cd c:\\Users\\aymen\\Desktop\\mcp2
    python mcp_server.py
    → MCP tools for AI assistants

Browser:
    Visit http://localhost:8000/docs
    → Interactive API documentation

╔═══════════════════════════════════════════════════════════════════════╗
║                          ✨ KEY FEATURES                                ║
╚═══════════════════════════════════════════════════════════════════════╝

✅ Natural Language Processing (via AI)
✅ Multiple Interface Options (Chatbot, MCP, Direct API)
✅ Data Validation & Duplicate Prevention
✅ RESTful API Design
✅ Auto-Generated Documentation
✅ Beginner-Friendly Code
✅ Modular Architecture
✅ Easy to Extend
"""
    
    print(diagram)
    
    # Save to file
    with open("architecture_visual.txt", "w", encoding="utf-8") as f:
        f.write(diagram)
    
    print("\n" + "="*70)
    print("✅ Diagram saved to: architecture_visual.txt")
    print("="*70)


if __name__ == "__main__":
    print_architecture()
