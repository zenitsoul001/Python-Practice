import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = "https://httpbin.org/bearer"

token = os.getenv("DEMO_API_TOKEN")

if not token:
    raise ValueError("DEMO_API_TOKEN is missing.")

#TODO 1: Create a headers dictionary
#Include Authorization: Bearer <token>
headers = {"Authorization": f"Bearer {token}"}

try:
    #TODO 2: Send a GET request
    #Include headers and timeout=10
    response = requests.get(url, headers=headers, timeout = 10)

    #TODO 3: Check response status
    response.raise_for_status()

    #TODO 4: Parse JSON response
    data = response.json()

    #TODO 5: Print authentication status
    print("Authenticated:", data["authenticated"])

except requests.exceptions.JSONDecodeError as error:
    print("Invalid JSON Response:", error)

except requests.exceptions.RequestException as error:
    print("API request failed:", error)