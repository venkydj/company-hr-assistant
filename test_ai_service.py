
from services.ai_service import classify_question

questions = [
    "How many leaves do I have?",
    "How much time off can I take?",
    "Show my previous leave applications",
    "What is the status of my last leave request?",
    "Tell me a joke"
]

for question in questions:

    intent = classify_question(question)

    print("Question:", question)
    print("AI Intent:", intent)
    print("-------------------------")
