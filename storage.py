
import json
import os


PROGRESS_FILE = "progress.json"



def load_progress():
    try:
        with open(PROGRESS_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        with open(PROGRESS_FILE, "w") as file:
            json.dump({}, file)
        return {}

    except json.JSONDecodeError:
        print("Progress file is empty or damaged. Starting fresh.")
        return {}



def save_result(player_name, result):
    progress = load_progress()

    if player_name not in progress:
        progress[player_name] = {"results": []}

    progress[player_name]["results"].append(result)

    with open(PROGRESS_FILE, "w") as file:
        json.dump(progress, file, indent=4)


def show_stats(player_name):
    progress = load_progress()

    if player_name not in progress:
        print("\nNo previous quiz records found.")
        return

    results = progress[player_name]["results"]

    if not results:
        print("\nNo quiz attempts yet.")
        return

    print("\nYour Quiz Statistics")
    print("-----------------------------")

    deck_names = sorted(set(item["deck"] for item in results))

    for deck_name in deck_names:
        deck_results = [
            item for item in results
            if item["deck"] == deck_name
        ]

        attempts = len(deck_results)

        best_percentage = max(
            (item["score"] / item["total"]) * 100
            for item in deck_results
            if item["total"] > 0
        )

        print("\nDeck:", deck_name)
        print("Attempts:", attempts)
        print("Best Score:", round(best_percentage, 2), "%")


def save_deck(deck):
    try:
        with open("decks.json", "r") as file:
            data = json.load(file)

        for existing in data["decks"]:
            if existing["name"].lower() == deck.name.lower():
                print("A deck with this name already exists.")
                return False

        new_questions = []

        for question in deck.questions:
            new_questions.append({
                "text": question.text,
                "answer": question.answer,
                "choices": question.choices
            })

        data["decks"].append({
            "name": deck.name,
            "questions": new_questions
        })

        with open("decks.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Online deck saved successfully!")
        return True

    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        print("Could not save the deck.")
        return False

