import os
from dotenv import load_dotenv

load_dotenv()

class AppConfig:

    def __init__(self, api_key, app_name):
        self.api_key = api_key
        self.app_name = app_name

    @classmethod
    def from_env(cls):
        api_key = os.getenv("AI_API_KEY")
        app_name = os.getenv("APP_NAME", "My App")

        if not api_key:
            raise ValueError("AI_API_KEY is missing.")

        return cls(api_key, app_name)

    def show_config(self):
        print(f"Application: {self.app_name}")
        print(f"API Key Configured: {bool(self.api_key)}")


config = AppConfig.from_env()
config.show_config()