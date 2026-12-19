import random
def load_questions():
    questions = []
    with open("questions.txt", "r") as file:
        for line in file:
            line = line.strip()
            if "|" in line:
                question, answer = line.split("|")
                questions.append((question, answer))
    return questions
def start_quiz():
    questions = load_questions()
    random.shuffle(questions)
    score = 0
    wrong_answers = []
    print("\nWelcome to Python Quiz!")
    print("-----------------------")
    for question, correct_answer in questions:
        print("\n" + question)
        user_answer = input("Your answer: ")
        if user_answer.strip().lower() == correct_answer.strip().lower():
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
            wrong_answers.append((question, correct_answer))
    print("\nQuiz Completed!")
    print("-----------------------")
    print("Your score:", score, "/", len(questions))
    percentage = (score / len(questions)) * 100
    print("Percentage:", round(percentage, 2), "%")
    if wrong_answers:
        print("\nQuestions you got wrong:")
        for question, answer in wrong_answers:
            print(question)
            print("Correct answer:", answer)
    print("\nThank you for playing!")
start_quiz()
