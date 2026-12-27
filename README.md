# QuizCraft: Flashcard & Quiz Trainer

## Description
QuizCraft is a Python-based quiz application that supports local quiz decks and online questions using the Open Trivia Database API.

## Features
- Python and DBMS quiz decks.
- Multiple-choice and typed-answer questions.
- Object-Oriented Programming using classes.
- Player progress tracking using JSON.
- Statistics for attempts and best scores.
- Fetch online quiz questions using a free API.
- Choose easy, medium or hard difficulty.
- Shuffle answer choices randomly.
- Decode HTML entities in API questions.
- Handle network errors and request timeouts.
- Offline fallback to local quiz decks.
- Save online quizzes as new local decks.

## Technologies Used
- Python
- Object-Oriented Programming (OOP)
- Requests Library
- REST API
- JSON
- File Handling
- Python Modules
- HTML Unescape

## Project Files
- `main.py` – Main application and menu.
- `models.py` – Question, Deck and QuizSession classes.
- `storage.py` – Saves and loads decks and quiz progress.
- `api.py` – Fetches questions from the online API.
- `test_api.py` – Tests the API connection.
- `decks.json` – Stores local quiz decks.

## Installation

Install the required library:

```bash
py -m pip install requests
```

## How to Run

```bash
py main.py
```

## API Used
Open Trivia Database: https://opentdb.com/api.php

## Developer
Python Engineering Internship Project – SkillMe
