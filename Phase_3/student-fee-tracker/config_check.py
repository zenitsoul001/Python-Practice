import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("AI_API_KEY")
app_name = os.getenv("APP_NAME", "My App")

print("Application:", app_name)
print("API key configured:", bool(api_key))