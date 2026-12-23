from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    database_url:str
    supabase_url:str
    supabase_anon_key:str

    model_config=SettingsConfigDict(
        env_file=".env",
        enable_decoding="utf-8"
    )

settings = Settings()