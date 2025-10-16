# 🤖 Student Registration Chatbot

## Quick Start

### 1. Make sure the backend is running
```bash
python backend.py
```

### 2. Run the chatbot
```bash
python chatbot.py
```

## Example Conversations

### Register a Student
```
You: Register a student named John Doe, email john@example.com, password 1234, role student, phone 123456, bio loves AI, specialite Computer Science, ville Tunis

Bot: ✅ Success! Student John Doe has been successfully registered with ID 1!
```

### Natural Language Examples
```
You: Can you register a new student? His name is Ahmed Ben Ali, email ahmed@test.com, password pass123, he's a student, phone is 98765432, bio is "passionate about machine learning", specialization is Data Science, and he lives in Sfax.

Bot: ✅ Success! Student Ahmed Ben Ali has been successfully registered with ID 2!
```

```
You: Add a student Sarah Smith, sarah@email.com, pw: abc123, she's an admin, phone 555-1234, bio "experienced educator", major is Education, city is Tunis

Bot: ✅ Success! Student Sarah Smith has been successfully registered with ID 3!
```

### List Students
```
You: Show me all students

Bot: 📚 Registered Students:

ID 1: John Doe
  📧 Email: john@example.com
  📞 Phone: 123456
  🎓 Specialization: Computer Science
  🏙️ City: Tunis
  👤 Role: student
```

### Get Specific Student
```
You: Get student with ID 1

Bot: ✅ Student Found:

ID: 1
Name: John Doe
Email: john@example.com
Phone: 123456
Specialization: Computer Science
City: Tunis
Role: student
Bio: loves AI
```

### Conversational Queries
```
You: How many students do we have?

Bot: Let me check... [Lists all students]
```

```
You: What's the information for student number 2?

Bot: [Shows student 2 details]
```

## Features

✅ **Natural Language Understanding** - Uses AI to understand various ways of asking
✅ **Automatic Information Extraction** - Extracts student details from conversational text
✅ **Friendly Responses** - Clear, emoji-enhanced messages
✅ **Error Handling** - Handles duplicate emails and missing information
✅ **Conversational** - Remembers context in the conversation

## How It Works

1. You type a message in natural language
2. The chatbot sends it to OpenRouter AI (Gemini model)
3. AI extracts the action and student information
4. Chatbot calls the backend API
5. Returns a friendly response

## Tips

- Be specific with student information when registering
- You can use natural language - no need for exact formats
- The bot will ask for clarification if information is missing
- Type 'quit' or 'exit' to end the conversation

## Troubleshooting

### "Backend doesn't seem to be running"
Start the backend first:
```bash
python backend.py
```

### "Error calling AI"
Check your API key in `chatbot.py` or `.env` file

### "Error: A student with this email already exists"
Each student must have a unique email address
