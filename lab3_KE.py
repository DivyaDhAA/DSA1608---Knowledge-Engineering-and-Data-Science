courses = {
    "coding": "Python Programming",
    "data": "Data Science",
    "design": "UI/UX Design",
    "security": "Cyber Security",
    "ai": "Artificial Intelligence"
}

print("Interests: coding, data, design, security, ai")

interest = input("Enter your interest: ").lower()

if interest in courses:
    print("Recommended Course:", courses[interest])
else:
    print("No course found")
