from dependency_injector import containers, providers
from app.core.config import settings, LLMProvider, OCRProvider
from app.llm.openai_client import OpenAIClient
from app.llm.azure_client import AzureOpenAIClient
from app.llm.local_client import LocalLLMClient
from app.ocr.tesseract_engine import TesseractEngine
from app.ocr.paddle_engine import PaddleEngine
from app.db.base import async_session_factory
from app.db.repositories.document_repo import SQLDocumentRepository

class Container(containers.DeclarativeContainer):
    config = providers.Configuration()

    ocr_engine = providers.Selector(
        config.ocr_provider,
        tesseract=providers.Singleton(TesseractEngine),
        paddle=providers.Singleton(PaddleEngine),
    )

    llm_client = providers.Selector(
        config.llm_provider,
        openai=providers.Singleton(OpenAIClient, api_key=config.openai_api_key),
        azure=providers.Singleton(AzureOpenAIClient),
        local=providers.Singleton(LocalLLMClient),
    )

    session_factory = providers.Object(async_session_factory)