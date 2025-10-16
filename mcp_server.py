"""
MCP Server for Student Registration System
Exposes three tools: list_students, get_student, and register_student_tool
"""
import asyncio
import httpx
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import json

# Backend API URL
BACKEND_URL = "http://localhost:8000"

# Create MCP server
app = Server("student-registration-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools"""
    return [
        Tool(
            name="list_students",
            description="Returns all registered students from the database",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_student",
            description="Returns a specific student by their ID",
            inputSchema={
                "type": "object",
                "properties": {
                    "student_id": {
                        "type": "integer",
                        "description": "The unique ID of the student"
                    }
                },
                "required": ["student_id"]
            }
        ),
        Tool(
            name="register_student_tool",
            description="Registers a new student with validation. All fields are required. Duplicate emails are not allowed.",
            inputSchema={
                "type": "object",
                "properties": {
                    "id": {
                        "type": "integer",
                        "description": "Unique student ID (optional, will be auto-assigned if not provided)"
                    },
                    "nom": {
                        "type": "string",
                        "description": "Last name of the student"
                    },
                    "prenom": {
                        "type": "string",
                        "description": "First name of the student"
                    },
                    "email": {
                        "type": "string",
                        "description": "Email address (must be unique)"
                    },
                    "mdp": {
                        "type": "string",
                        "description": "Password (minimum 4 characters)"
                    },
                    "role": {
                        "type": "string",
                        "description": "Role (e.g., 'student', 'admin')"
                    },
                    "phone": {
                        "type": "string",
                        "description": "Phone number"
                    },
                    "bio": {
                        "type": "string",
                        "description": "Biography or description"
                    },
                    "specialite": {
                        "type": "string",
                        "description": "Specialization or major"
                    },
                    "ville": {
                        "type": "string",
                        "description": "City of residence"
                    }
                },
                "required": ["nom", "prenom", "email", "mdp", "role", "phone", "bio", "specialite", "ville"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Handle tool calls"""
    
    async with httpx.AsyncClient() as client:
        try:
            if name == "list_students":
                # Get all students
                response = await client.get(f"{BACKEND_URL}/students")
                response.raise_for_status()
                students = response.json()
                
                if not students:
                    return [TextContent(
                        type="text",
                        text="No students are currently registered in the system."
                    )]
                
                # Format the response
                result = "📚 **Registered Students**\n\n"
                for student in students:
                    result += f"**ID {student['id']}**: {student['prenom']} {student['nom']}\n"
                    result += f"  📧 Email: {student['email']}\n"
                    result += f"  📞 Phone: {student['phone']}\n"
                    result += f"  🎓 Specialization: {student['specialite']}\n"
                    result += f"  🏙️ City: {student['ville']}\n"
                    result += f"  👤 Role: {student['role']}\n"
                    result += f"  📝 Bio: {student['bio']}\n\n"
                
                return [TextContent(type="text", text=result)]
            
            elif name == "get_student":
                # Get specific student
                student_id = arguments.get("student_id")
                if student_id is None:
                    return [TextContent(
                        type="text",
                        text="❌ Error: student_id is required"
                    )]
                
                response = await client.get(f"{BACKEND_URL}/students/{student_id}")
                
                if response.status_code == 404:
                    return [TextContent(
                        type="text",
                        text=f"❌ Error: Student with ID {student_id} not found"
                    )]
                
                response.raise_for_status()
                student = response.json()
                
                # Format the response
                result = f"✅ **Student Found**\n\n"
                result += f"**ID**: {student['id']}\n"
                result += f"**Name**: {student['prenom']} {student['nom']}\n"
                result += f"**Email**: {student['email']}\n"
                result += f"**Phone**: {student['phone']}\n"
                result += f"**Specialization**: {student['specialite']}\n"
                result += f"**City**: {student['ville']}\n"
                result += f"**Role**: {student['role']}\n"
                result += f"**Bio**: {student['bio']}\n"
                
                return [TextContent(type="text", text=result)]
            
            elif name == "register_student_tool":
                # Register new student
                student_data = {
                    "nom": arguments.get("nom"),
                    "prenom": arguments.get("prenom"),
                    "email": arguments.get("email"),
                    "mdp": arguments.get("mdp"),
                    "role": arguments.get("role"),
                    "phone": arguments.get("phone"),
                    "bio": arguments.get("bio"),
                    "specialite": arguments.get("specialite"),
                    "ville": arguments.get("ville")
                }
                
                # Add ID if provided
                if "id" in arguments and arguments["id"] is not None:
                    student_data["id"] = arguments["id"]
                
                response = await client.post(
                    f"{BACKEND_URL}/students",
                    json=student_data
                )
                
                if response.status_code == 400:
                    error_detail = response.json().get("detail", "Unknown error")
                    return [TextContent(
                        type="text",
                        text=f"❌ Error: {error_detail}"
                    )]
                
                response.raise_for_status()
                student = response.json()
                
                # Return success message
                result = f"🎉 **Student Successfully Registered!**\n\n"
                result += f"**Name**: {student['prenom']} {student['nom']}\n"
                result += f"**ID**: {student['id']}\n"
                result += f"**Email**: {student['email']}\n"
                result += f"**Specialization**: {student['specialite']}\n"
                result += f"**City**: {student['ville']}\n\n"
                result += f"Student {student['prenom']} {student['nom']} has been successfully registered in the system!"
                
                return [TextContent(type="text", text=result)]
            
            else:
                return [TextContent(
                    type="text",
                    text=f"❌ Error: Unknown tool '{name}'"
                )]
        
        except httpx.HTTPError as e:
            return [TextContent(
                type="text",
                text=f"❌ Error communicating with backend: {str(e)}"
            )]
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"❌ Error: {str(e)}"
            )]


async def main():
    """Run the MCP server"""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    print("Starting Student Registration MCP Server...")
    asyncio.run(main())
