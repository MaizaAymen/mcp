# Student Registration System - Usage Guide

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Backend
Open a terminal and run:
```bash
python backend.py
```

The API will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### 3. Start the MCP Server
Open another terminal and run:
```bash
python mcp_server.py
```

### 4. Test the System
Open a third terminal and run:
```bash
python test_system.py
```

## Using with AI Assistant

Once both servers are running, you can interact with the system using natural language commands:

### Register a Student
```
"Register student John Doe, email john@example.com, password 1234, role student, phone 123456, bio loves AI, specialite Computer Science, ville Tunis."
```

The AI will extract the information and call `register_student_tool()` with:
- nom: "Doe"
- prenom: "John"
- email: "john@example.com"
- mdp: "1234"
- role: "student"
- phone: "123456"
- bio: "loves AI"
- specialite: "Computer Science"
- ville: "Tunis"

Expected response:
```
🎉 Student Successfully Registered!

Name: John Doe
ID: 1
Email: john@example.com
Specialization: Computer Science
City: Tunis

Student John Doe has been successfully registered in the system!
```

### List All Students
```
"List all students"
```

Expected response:
```
📚 Registered Students

ID 1: John Doe
  📧 Email: john@example.com
  📞 Phone: 123456
  🎓 Specialization: Computer Science
  🏙️ City: Tunis
  👤 Role: student
  📝 Bio: loves AI
```

### Get a Specific Student
```
"Get student with ID 1"
```

Expected response:
```
✅ Student Found

ID: 1
Name: John Doe
Email: john@example.com
Phone: 123456
Specialization: Computer Science
City: Tunis
Role: student
Bio: loves AI
```

## Error Handling

### Duplicate Email
If you try to register a student with an email that already exists:
```
❌ Error: A student with this email already exists.
```

### Student Not Found
If you try to get a student with an ID that doesn't exist:
```
❌ Error: Student with ID 999 not found
```

### Missing Fields
If required fields are missing during registration:
```
❌ Error: Missing required field 'email'
```

## API Endpoints

The FastAPI backend exposes the following endpoints:

- `GET /` - Root endpoint
- `GET /students` - List all students
- `GET /students/{student_id}` - Get specific student
- `POST /students` - Register new student
- `DELETE /students/{student_id}` - Delete student

## MCP Tools

The MCP server exposes three tools:

1. **list_students()** - Returns all registered students
2. **get_student(student_id: int)** - Returns a specific student
3. **register_student_tool(...)** - Registers a new student

## Configuration

You can modify the backend URL in `mcp_server.py`:
```python
BACKEND_URL = "http://localhost:8000"
```

You can change the server port in `backend.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8000)
```

## Troubleshooting

### Backend won't start
- Make sure port 8000 is not already in use
- Check that all dependencies are installed: `pip install -r requirements.txt`

### MCP server can't connect to backend
- Verify the backend is running at `http://localhost:8000`
- Check the `BACKEND_URL` in `mcp_server.py`

### Student registration fails
- Ensure all required fields are provided
- Check that the email is not already registered
- Verify password is at least 4 characters

## Next Steps

- Add database persistence (PostgreSQL, MongoDB, etc.)
- Implement authentication and authorization
- Add more validation rules
- Create a frontend interface
- Add more student operations (update, search, etc.)
