
questions = [
    {
        "question":"what is the difference between 20 and 12?",
        "options":["a) 9", "b) 10", "c) 7", "d) 8"],
        "answer": "d"
    },
    {
        "question":"what is the opposite of good?",
        "options":["a) Bad", "b) Worst", "c) Better", "d) Best"],
        "answer": "a"
    },
    {
        "question":"which of this number is the greatest  3, 45, 105, 19?",
        "options":["a) 3", "b) 45", "c) 105", "d) 19"],
        "answer": "c"

    },
    {
        "question":"how many days are there in a leap year?",
        "options":["a) 364", "b) 366", "c) 365", "d) 367"],
        "answer": "b"
    },
    {
        "question":"what is the colour of a leaf?",
        "options":["a) black", "b) brown", "c) gold", "d) green"],
        "answer": "d"

    }

]

score = 0

for i, q in enumerate(questions, start=1):
    print(f"Question {i}: {q['question']}")
    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (a/b/c/d): ").lower()

    if answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
     print(f"Wrong. The correct answer is {q['answer']})\n")

print("Test completed!")
print("Your final score is:", score, "out of", len(questions))


