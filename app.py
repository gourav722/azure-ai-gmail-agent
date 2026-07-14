from agents.personal_assistant import PersonalAssistant

assistant = PersonalAssistant()

print("=" * 50)
print("Azure AI Personal Assistant")
print("=" * 50)
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("\nGoodbye Gourav! 👋")
        break

    answer = assistant.ask(question)

    print("\nAI:", answer)
    print()