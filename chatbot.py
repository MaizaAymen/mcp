"""
Simple Student Registration Chatbot - Beginner Friendly!
This chatbot helps register students by understanding what you type.
"""
import requests
import re

# ====== CONFIGURATION ======
API_KEY = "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"
AI_URL = "https://openrouter.ai/api/v1/chat/completions"
BACKEND_URL = "http://localhost:8000"

# ====== HELPER FUNCTIONS ======

def ask_ai(user_message):
    """Send message to AI and get response"""
    try:
        response = requests.post(
            url=AI_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "google/gemini-2.0-flash-exp:free",
                "messages": [
                    {"role": "system", "content": "Extract student info and return JSON with: nom, prenom, email, mdp, role, phone, bio, specialite, ville. If user says 'list students' return {action: list}. If user says 'get student ID X' return {action: get, id: X}"},
                    {"role": "user", "content": user_message}
                ],
            },
            timeout=10
        )
        return response.json()["choices"][0]["message"]["content"]
    except requests.exceptions.Timeout:
        return "⏱️ AI is taking too long. Please try again."
    except requests.exceptions.RequestException as e:
        if "429" in str(e):
            return "⚠️ Too many requests. Please wait a moment and try again."
        return f"❌ AI Error: {str(e)}"


def extract_json(text):
    """Find and parse JSON from AI response"""
    try:
        # Remove markdown code blocks if present
        text = re.sub(r'```json\s*|\s*```', '', text)
        # Find JSON object
        match = re.search(r'\{[^{}]*\}', text)
        if match:
            import json
            return json.loads(match.group(0))
    except:
        pass
    return None


def register_student(data):
    """Register a new student in the system"""
    try:
        response = requests.post(f"{BACKEND_URL}/students", json=data)
        if response.status_code == 200:
            student = response.json()
            return f"✅ Registered: {student['prenom']} {student['nom']} (ID: {student['id']})"
        else:
            error = response.json().get("detail", "Unknown error")
            return f"❌ Error: {error}"
    except Exception as e:
        return f"❌ Backend error: {str(e)}"


def list_all_students():
    """Show all registered students"""
    try:
        response = requests.get(f"{BACKEND_URL}/students")
        students = response.json()
        
        if not students:
            return "📚 No students registered yet."
        
        result = "📚 All Students:\n"
        for s in students:
            result += f"\nID {s['id']}: {s['prenom']} {s['nom']}\n"
            result += f"  📧 {s['email']} | 🎓 {s['specialite']} | 🏙️ {s['ville']}\n"
        return result
    except Exception as e:
        return f"❌ Error: {str(e)}"


def get_student_by_id(student_id):
    """Get info about one student"""
    try:
        response = requests.get(f"{BACKEND_URL}/students/{student_id}")
        if response.status_code == 404:
            return f"❌ Student ID {student_id} not found."
        
        s = response.json()
        result = f"✅ Student Found:\n\n"
        result += f"ID: {s['id']} | {s['prenom']} {s['nom']}\n"
        result += f"📧 {s['email']} | 📞 {s['phone']}\n"
        result += f"🎓 {s['specialite']} | 🏙️ {s['ville']}\n"
        result += f"Bio: {s['bio']}"
        return result
    except Exception as e:
        return f"❌ Error: {str(e)}"


# ====== MAIN CHATBOT ======

def run_chatbot():
    """Start the chatbot conversation"""
    print("=" * 60)
    print("🤖 Student Registration Chatbot")
    print("=" * 60)
    print("\nI can help you:")
    print("  1. Register students")
    print("  2. List all students")
    print("  3. Get student by ID")
    print("\nType 'quit' to exit\n")
    print("=" * 60)
    
    while True:
        try:
            # Get user input
            user_input = input("\n💬 You: ").strip()
            
            # Check if user wants to quit
            if not user_input:
                continue
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\n👋 Goodbye!")
                break
            
            # Simple keyword detection (fallback if AI is slow)
            if "list" in user_input.lower():
                print("\n🤖 Bot:", list_all_students())
                continue
            
            # Ask AI to understand the message
            print("\n🤔 Thinking...")
            ai_response = ask_ai(user_input)
            
            # Check for AI errors
            if ai_response.startswith("❌") or ai_response.startswith("⚠️") or ai_response.startswith("⏱️"):
                print(f"\n🤖 Bot: {ai_response}")
                continue
            
            # Try to extract action from AI response
            data = extract_json(ai_response)
            
            if data:
                # Check what action to take
                if "action" in data:
                    if data["action"] == "list":
                        print("\n🤖 Bot:", list_all_students())
                    elif data["action"] == "get":
                        print("\n🤖 Bot:", get_student_by_id(data.get("id")))
                else:
                    # If no action, assume it's registration data
                    print("\n🤖 Bot:", register_student(data))
            else:
                # If we can't extract JSON, show AI response
                print(f"\n🤖 Bot: {ai_response}")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


# ====== START THE PROGRAM ======

if __name__ == "__main__":
    # Check if backend is running
    try:
        requests.get(BACKEND_URL, timeout=2)
        print("✅ Backend is running!\n")
    except:
        print("❌ Backend not running! Start it first: python backend.py\n")
        exit(1)
    
    # Run the chatbot
    run_chatbot()
