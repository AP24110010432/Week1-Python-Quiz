
import random
from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = str(answer).strip()
        self.choices = choices

    def check(self, user_answer):
        user_answer = user_answer.strip()

        if self.choices:
            if user_answer.upper() == self.answer.upper():
                return True

            # Also accept the full correct option text
            correct_index = ord(self.answer.upper()) - ord("A")
            if 0 <= correct_index < len(self.choices):
                correct_text = self.choices[correct_index]
                correct_text = correct_text.split(")", 1)[-1].strip()
                return user_answer.lower() == correct_text.lower()

            return False

        return user_answer.lower() == self.answer.lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = []

        for item in questions:
            question = Question(
                item["text"],
                item["answer"],
                item.get("choices")
            )
            self.questions.append(question)


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def run(self):
        score = 0
        questions = self.deck.questions.copy()
        random.shuffle(questions)

        print("\nStarting", self.deck.name, "Quiz!")
        print("-----------------------------")

        for number, question in enumerate(questions, start=1):
            print("\nQuestion", number)
            print(question.text)

            if question.choices:
                for choice in question.choices:
                    print(choice)

            user_answer = input("Your answer: ")

            if question.check(user_answer):
                print("Correct!")
                score += 1
            else:
                print("Wrong!")
                print("Correct answer:", question.answer)

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": len(questions),
            "date": datetime.now().isoformat(timespec="seconds")
        }

        return result
