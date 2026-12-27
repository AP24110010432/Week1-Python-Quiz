
import json

from models import Deck, QuizSession
from storage import save_result, show_stats, save_deck
from api import fetch_questions


def load_decks():
    try:
        with open("decks.json", "r") as file:
            data = json.load(file)

        decks = []

        for item in data["decks"]:
            deck = Deck(item["name"], item["questions"])
            decks.append(deck)

        return decks

    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        print("Could not load local decks.")
        return []


def play_deck(deck, player_name):
    session = QuizSession(deck)
    result = session.run()

    save_result(player_name, result)

    print("\nQuiz Completed!")
    print("Your Score:", result["score"], "/", result["total"])

    if result["total"] > 0:
        percentage = (result["score"] / result["total"]) * 100
        print("Percentage:", round(percentage, 2), "%")

    print("Progress saved successfully!")


def choose_local_deck(player_name):
    decks = load_decks()

    if not decks:
        print("No local decks available.")
        return

    print("\nAvailable Local Decks")

    for number, deck in enumerate(decks, start=1):
        print(number, ".", deck.name)

    choice = input("Choose a deck: ").strip()

    if choice.isdigit():
        index = int(choice) - 1

        if 0 <= index < len(decks):
            play_deck(decks[index], player_name)
        else:
            print("Invalid deck number.")
    else:
        print("Please enter a valid number.")


def online_quiz(player_name):
    amount_text = input("Number of questions (5-10): ").strip()

    if not amount_text.isdigit():
        print("Please enter a valid number.")
        return

    amount = int(amount_text)

    if not 5 <= amount <= 10:
        print("Choose between 5 and 10 questions.")
        return

    print("\nChoose Difficulty")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Any difficulty")

    difficulty_choice = input("Enter your choice: ").strip()

    difficulties = {
        "1": "easy",
        "2": "medium",
        "3": "hard",
        "4": None
    }

    if difficulty_choice not in difficulties:
        print("Invalid difficulty choice.")
        return

    difficulty = difficulties[difficulty_choice]

    print("\nFetching online questions...")

    deck = fetch_questions(amount, difficulty)

    if deck is None:
        print("\nOnline quiz is unavailable.")
        print("You can continue with your local decks.")
        choose_local_deck(player_name)
        return

    play_deck(deck, player_name)

    save_choice = input(
        "\nSave this online quiz as a new deck? (yes/no): "
    ).strip().lower()

    if save_choice in ("yes", "y"):
        deck_name = input("Enter a name for the deck: ").strip()

        if deck_name:
            deck.name = deck_name
            save_deck(deck)
        else:
            print("Deck name cannot be empty.")


def main():
    print("==============================")
    print("       QUIZCRAFT")
    print(" Flashcard & Quiz Trainer")
    print("==============================")

    player_name = input("Enter your name: ").strip()

    while not player_name:
        print("Name cannot be empty.")
        player_name = input("Enter your name: ").strip()

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Choose a local deck and play")
        print("2. Online quiz")
        print("3. View my stats")
        print("4. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            choose_local_deck(player_name)

        elif choice == "2":
            online_quiz(player_name)

        elif choice == "3":
            show_stats(player_name)

        elif choice == "4":
            print("\nThank you for using QuizCraft!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
