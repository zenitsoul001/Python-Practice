import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status() # Raise an error for bad responses (4xx and 5xx)

    user_data = response.json()

    print("Name:", user_data["name"])
    print("Username:", user_data["username"])
    print("Email:", user_data["email"])
    print("Phone Number:", user_data["phone"])
    print("Company Name:", user_data["company"]["name"])
    print("City:", user_data["address"]["city"])

except requests.exceptions.JSONDecodeError as error:
    print("Invalid JSON response:", error)

except requests.exceptions.RequestException as error:
    print("API request failed:", error)