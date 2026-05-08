from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from enum import Enum

class LLMProvider(str, Enum):
    OPENAI = "openai"
    AZURE = "azure"
    LOCAL = "local"

class OCRProvider(str, Enum):
    TESSERACT = "tesseract"
    PADDLE = "paddle"

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # DB
    database_url: str = Field(..., alias="DATABASE_URL")

    # LLM
    llm_provider: LLMProvider = LLMProvider.OPENAI
    openai_api_key: str = ""
    azure_openai_endpoint: str = ""
    azure_openai_key: str = ""
    local_llm_url: str = "http://localhost:11434"

    # OCR
    ocr_provider: OCRProvider = OCRProvider.TESSERACT

    # App
    max_file_size_mb: int = 10
    allowed_extensions: list[str] = [".pdf", ".png", ".jpg", ".jpeg"]

settings = Settings()