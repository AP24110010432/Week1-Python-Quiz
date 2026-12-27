
import requests

url = "https://opentdb.com/api.php"

params = {
    "amount": 5,
    "type": "multiple"
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    print("Response Code:", data["response_code"])
    print("API Questions:")

    for question in data["results"]:
        print("\nQuestion:", question["question"])
        print("Correct Answer:", question["correct_answer"])

except requests.RequestException as error:
    print("Could not connect to the API:", error)
