print("=====================")
print("Enterprise RAG Chatbot")
print("=====================\n")
documents = [
    "The employee is entitled to 30 days of paid leave every year.",
    "The contract can be terminated with a 30-day written notice.",
    "Confidential information must not be shared with third parties.",
    "Employees must follow company safety policies at all times.",
    "The company provides medical insurance for all permanent employees."
]
print("Chatbot is Ready")
print("Type 'exit' to stop\n")
while True:
    question = input("Ask a Question: ").lower()
    if question == "exit":
        print("Thank you for using the Chatbot")
        break
    found = False
    for doc in documents:
        words = question.split()
        for word in words:
            if word in doc.lower():
                print("\nAnswer:")
                print(doc)
                print()
                found = True
                break
        if found:
            break
    if not found:
        print("\nSorry not a relevant information found.\n")