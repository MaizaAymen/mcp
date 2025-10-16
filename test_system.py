"""
Test script to verify the Student Registration System
"""
import httpx
import asyncio


async def test_backend():
    """Test the backend API"""
    print("=" * 60)
    print("Testing Student Registration System Backend")
    print("=" * 60)
    
    async with httpx.AsyncClient() as client:
        # Test 1: Register a student
        print("\n✅ Test 1: Register a new student")
        student_data = {
            "nom": "Doe",
            "prenom": "John",
            "email": "john@example.com",
            "mdp": "1234",
            "role": "student",
            "phone": "123456",
            "bio": "Loves AI and programming",
            "specialite": "Computer Science",
            "ville": "Tunis"
        }
        
        try:
            response = await client.post("http://localhost:8000/students", json=student_data)
            if response.status_code == 200:
                student = response.json()
                print(f"   ✓ Student registered: {student['prenom']} {student['nom']} (ID: {student['id']})")
            else:
                print(f"   ✗ Failed: {response.text}")
        except Exception as e:
            print(f"   ✗ Error: {e}")
        
        # Test 2: List all students
        print("\n✅ Test 2: List all students")
        try:
            response = await client.get("http://localhost:8000/students")
            if response.status_code == 200:
                students = response.json()
                print(f"   ✓ Found {len(students)} student(s)")
                for s in students:
                    print(f"      - ID {s['id']}: {s['prenom']} {s['nom']} ({s['email']})")
            else:
                print(f"   ✗ Failed: {response.text}")
        except Exception as e:
            print(f"   ✗ Error: {e}")
        
        # Test 3: Get specific student
        print("\n✅ Test 3: Get student with ID 1")
        try:
            response = await client.get("http://localhost:8000/students/1")
            if response.status_code == 200:
                student = response.json()
                print(f"   ✓ Student found: {student['prenom']} {student['nom']}")
                print(f"      Email: {student['email']}")
                print(f"      Specialization: {student['specialite']}")
            else:
                print(f"   ✗ Failed: {response.text}")
        except Exception as e:
            print(f"   ✗ Error: {e}")
        
        # Test 4: Try to register duplicate email
        print("\n✅ Test 4: Test duplicate email detection")
        try:
            response = await client.post("http://localhost:8000/students", json=student_data)
            if response.status_code == 400:
                print(f"   ✓ Duplicate email correctly rejected: {response.json()['detail']}")
            else:
                print(f"   ✗ Duplicate email was not rejected!")
        except Exception as e:
            print(f"   ✗ Error: {e}")
        
        # Test 5: Register another student
        print("\n✅ Test 5: Register another student")
        student_data_2 = {
            "nom": "Smith",
            "prenom": "Jane",
            "email": "jane@example.com",
            "mdp": "5678",
            "role": "student",
            "phone": "654321",
            "bio": "Passionate about data science",
            "specialite": "Data Science",
            "ville": "Sfax"
        }
        
        try:
            response = await client.post("http://localhost:8000/students", json=student_data_2)
            if response.status_code == 200:
                student = response.json()
                print(f"   ✓ Student registered: {student['prenom']} {student['nom']} (ID: {student['id']})")
            else:
                print(f"   ✗ Failed: {response.text}")
        except Exception as e:
            print(f"   ✗ Error: {e}")
    
    print("\n" + "=" * 60)
    print("Testing Complete!")
    print("=" * 60)


if __name__ == "__main__":
    print("\nMake sure the backend is running at http://localhost:8000")
    print("You can start it with: python backend.py\n")
    
    try:
        asyncio.run(test_backend())
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
