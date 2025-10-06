"""
Minimal configuration for MVP
"""

import os

class Settings:
    # Facebook Messenger
    facebook_app_secret: str = os.getenv("FACEBOOK_APP_SECRET", "")
    facebook_page_access_token: str = os.getenv("FACEBOOK_PAGE_ACCESS_TOKEN", "")
    facebook_verify_token: str = os.getenv("FACEBOOK_VERIFY_TOKEN", "")
    
    # OpenAI
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    
    # Google Sheets
    google_sheets_id: str = os.getenv("GOOGLE_SHEETS_ID", "")

settings = Settings()