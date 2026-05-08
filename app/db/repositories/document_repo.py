from abc import ABC, abstractmethod
from sqlalchemy import select
from app.db.models import Document


class AbstractDocumentRepository(ABC):
    @abstractmethod
    async def save(self, doc: Document) -> Document: ...
    @abstractmethod
    async def get_by_id(self, doc_id: str) -> Document | None: ...
    @abstractmethod
    async def list_all(self) -> list[Document]: ...


class SQLDocumentRepository(AbstractDocumentRepository):
    def __init__(self, session):
        self.session = session

    async def save(self, doc: Document) -> Document:
        self.session.add(doc)
        await self.session.commit()
        await self.session.refresh(doc)
        return doc

    async def get_by_id(self, doc_id: str) -> Document | None:
        return await self.session.get(Document, doc_id)

    async def list_all(self) -> list[Document]:
        result = await self.session.execute(
            select(Document).order_by(Document.created_at.desc())
        )
        return result.scalars().all()