import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "Canada Study Visa Application",
    "body": "Student Aman applied for MBA admission",
    "userId": 5
}

try:
    response = requests.post(
        url,
        json=payload,
        timeout=10
    )

    response.raise_for_status()

    result = response.json()

    print("Status Code:", response.status_code)
    print("Post ID:", result["id"])
    print("Title:", result["title"])
    print("Body:", result["body"])
    print("User ID:", result["userId"])

except requests.exceptions.JSONDecodeError as error:
    print("Invalid JSON response:", error)

except requests.exceptions.RequestException as error:
    print("API request failed:", error)