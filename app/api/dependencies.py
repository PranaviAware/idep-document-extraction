from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import async_session_factory
from app.core.container import Container
from app.services.extraction_service import ExtractionService
from dependency_injector.wiring import inject, Provide

async def get_db_session() -> AsyncSession:
    async with async_session_factory() as session:
        yield session

@inject
def get_extraction_service(
    session: AsyncSession = Depends(get_db_session),
    container: Container = Depends(lambda: Container()),
) -> ExtractionService:
    from app.core.config import settings
    from app.ocr.tesseract_engine import TesseractEngine
    from app.llm.openai_client import OpenAIClient

    ocr = TesseractEngine()
    llm = OpenAIClient(api_key=settings.openai_api_key)

    from app.db.repositories.document_repo import SQLDocumentRepository
    repo = SQLDocumentRepository(session)

    return ExtractionService(ocr=ocr, llm=llm, repo=repo)