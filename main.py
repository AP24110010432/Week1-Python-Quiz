
import json
from models import Deck, QuizSession
from storage import save_result, show_stats


def load_decks():
    with open("decks.json", "r") as file:
        data = json.load(file)

    decks = []

    for item in data["decks"]:
        deck = Deck(item["name"], item["questions"])
        decks.append(deck)

    return decks


def main():
    print("==============================")
    print("       QUIZCRAFT")
    print(" Flashcard & Quiz Trainer")
    print("==============================")

    player_name = input("Enter your name: ").strip()

    while not player_name:
        print("Name cannot be empty.")
        player_name = input("Enter your name: ").strip()

    decks = load_decks()

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Choose a deck and play")
        print("2. View my stats")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\nAvailable Decks")

            for number, deck in enumerate(decks, start=1):
                print(number, ".", deck.name)

            deck_choice = input("Choose a deck: ").strip()

            if deck_choice.isdigit():
                index = int(deck_choice) - 1

                if 0 <= index < len(decks):
                    selected_deck = decks[index]

                    session = QuizSession(selected_deck)
                    result = session.run()

                    save_result(player_name, result)

                    print("\nQuiz Completed!")
                    print(
                        "Your Score:",
                        result["score"],
                        "/",
                        result["total"]
                    )

                    percentage = (
                        result["score"] / result["total"]
                    ) * 100

                    print("Percentage:", round(percentage, 2), "%")
                    print("Progress saved successfully!")

                else:
                    print("Invalid deck number.")

            else:
                print("Please enter a valid number.")

        elif choice == "2":
            show_stats(player_name)

        elif choice == "3":
            print("\nThank you for using QuizCraft!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
