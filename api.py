
import requests
import random
import html

from models import Question, Deck


API_URL = "https://opentdb.com/api.php"


def fetch_questions(amount, difficulty=None):
    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        response_code = data.get("response_code")

        if response_code == 1:
            print("Not enough questions available.")
            return None

        if response_code == 2:
            print("Invalid API request parameters.")
            return None

        if response_code == 5:
            print("API rate limit reached. Please wait.")
            return None

        if response_code != 0:
            print("The API returned an unexpected response.")
            return None

        api_questions = data.get("results", [])

        if not api_questions:
            print("No questions were received.")
            return None

        questions = []

        for item in api_questions:
            question_text = html.unescape(item["question"])
            correct_answer = html.unescape(
                item["correct_answer"]
            )

            incorrect_answers = [
                html.unescape(answer)
                for answer in item["incorrect_answers"]
            ]

            options = incorrect_answers + [correct_answer]
            random.shuffle(options)

            choices = [
                f"{chr(65 + index)}) {answer}"
                for index, answer in enumerate(options)
            ]

            correct_letter = chr(65 + options.index(correct_answer))

            question = Question(
                question_text,
                correct_letter,
                choices
            )

            questions.append(question)

        return Deck("Online Quiz", questions)

    except requests.Timeout:
        print("The request took too long. Please try again.")

    except requests.ConnectionError:
        print("No internet connection. You can use local decks.")

    except requests.RequestException:
        print("Could not retrieve questions from the API.")

    except (ValueError, KeyError, TypeError):
        print("The API returned unexpected data.")

    return None
