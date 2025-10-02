questions = [
    {
        "question": "Explain the difference between financial accounting and management accounting.",
        "keywords": {
            "external": 2,
            "internal": 2,
            "decision making": 1,
            "reporting": 1
        }
    },
    {
        "question": "What are the main objectives of financial accounting?",
        "keywords": {
            "recording": 2,
            "summarizing": 2,
            "reporting": 2,
            "financial position": 2
        }
    },
    {
        "question": "List and explain the main financial statements prepared by a company.",
        "keywords": {
            "income statement": 2,
            "balance sheet": 2,
            "cash flow": 2,
            "statement of changes in equity": 2
        }
    },
    {
        "question": "Describe the importance of the double-entry system in accounting.",
        "keywords": {
            "debit": 2,
            "credit": 2,
            "accuracy": 1,
            "fraud prevention": 1
        }
    },
    {
        "question": "What are the limitations of financial accounting?",
        "keywords": {
            "historical": 2,
            "non-monetary": 2,
            "inflation": 2,
            "estimates": 1
        }
    }
]



total_score = 0
max_score = sum(sum(q["keywords"].values()) for q in questions)

for q in questions:
    print("\n", q["question"])
    answer = input("Your answer: ").lower()
    
    question_score = 0
    for keyword, weight in q["keywords"].items():
        if keyword in answer:
            question_score += weight

    total_score += question_score
    print(f"Marks for this question: {question_score}/{sum(q['keywords'].values())}")

print("\n--- Quiz Finished ---")
print(f"Your total score: {total_score}/{max_score}")
