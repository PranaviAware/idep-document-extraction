from app.ocr.base import OCREngine
from app.llm.base import LLMClient
from app.extraction.template_registry import registry
from app.db.repositories.document_repo import AbstractDocumentRepository
from app.db.models import Document
from app.core.logging import log_aspect
from app.core.exceptions import OCRFailureError, LLMExtractionError
from PIL import Image
import io, uuid

class ExtractionService:
    def __init__(
        self,
        ocr: OCREngine,
        llm: LLMClient,
        repo: AbstractDocumentRepository,
    ):
        self.ocr = ocr
        self.llm = llm
        self.repo = repo

    @log_aspect("service.extract_document")
    async def process(
        self,
        file_bytes: bytes,
        filename: str,
        doc_type: str,
    ) -> Document:
        doc = Document(
            id=uuid.uuid4(),
            filename=filename,
            doc_type=doc_type,
            status="processing",
        )
        doc = await self.repo.save(doc)

        try:
            image = Image.open(io.BytesIO(file_bytes)).convert("RGB")
            raw_text = self.ocr.extract_text(image)
            doc.raw_text = raw_text

            extractor = registry.get(doc_type, self.llm)
            extracted = await extractor.extract(raw_text)

            doc.extracted_fields = extracted
            doc.status = "done"
        except Exception as e:
            doc.status = "failed"
            await self.repo.save(doc)
            raise

        return await self.repo.save(doc)