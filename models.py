
from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = str(answer).strip()
        self.choices = choices or []

    def check(self, user_answer):
        user_answer = user_answer.strip()

        if not self.choices:
            return user_answer.lower() == self.answer.lower()

        correct_answer = self.answer

        # Check if the answer is stored as A, B, C or D
        if len(correct_answer) == 1 and correct_answer.upper() in "ABCD":
            correct_index = ord(correct_answer.upper()) - ord("A")

            if user_answer.upper() == correct_answer.upper():
                return True

            if 0 <= correct_index < len(self.choices):
                correct_text = self.choices[correct_index]
                correct_text = correct_text.split(")", 1)[-1].strip()
                return user_answer.lower() == correct_text.lower()

        # Check if the answer is stored as the full answer
        if user_answer.lower() == correct_answer.lower():
            return True

        for choice in self.choices:
            choice_text = choice.split(")", 1)[-1].strip()

            if choice_text.lower() == correct_answer.lower():
                return user_answer.lower() == choice_text.lower()

        return False


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = []

        for item in questions:
            if isinstance(item, Question):
                self.questions.append(item)
            else:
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
        questions = self.deck.questions

        print("\n==========", self.deck.name, "==========")

        for number, question in enumerate(questions, start=1):
            print("\nQuestion", number)
            print(question.text)

            if question.choices:
                for choice in question.choices:
                    print(choice)

            user_answer = input("Your answer: ").strip()

            if question.check(user_answer):
                print("Correct!")
                score += 1
            else:
                print("Incorrect!")

                if question.choices and len(question.answer) == 1:
                    index = ord(question.answer.upper()) - ord("A")
                    if 0 <= index < len(question.choices):
                        print("Correct answer:", question.choices[index])
                else:
                    print("Correct answer:", question.answer)

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": len(questions),
            "date": datetime.now().isoformat(timespec="seconds")
        }

        return result
