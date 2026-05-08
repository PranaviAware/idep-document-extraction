# app/extraction/base.py
from abc import ABC, abstractmethod
from pydantic import BaseModel
from app.llm.base import LLMClient
from jinja2 import Environment, FileSystemLoader
import json

env = Environment(loader=FileSystemLoader("prompts/"))

class DocumentExtractor(ABC):
    """
    Template Method pattern:
    extract() defines the algorithm skeleton.
    Subclasses override _get_schema() and _prompt_template().
    """
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client

    @abstractmethod
    def doc_type(self) -> str: ...

    @abstractmethod
    def _prompt_template(self) -> str: ...  # Jinja2 template name

    @abstractmethod
    def _output_schema(self) -> type[BaseModel]: ...

    async def extract(self, raw_text: str) -> dict:
        template = env.get_template(self._prompt_template())
        system_prompt = "You are a document parsing assistant. Return only valid JSON."
        user_prompt = template.render(raw_text=raw_text)
        raw_json = await self.llm.complete(system_prompt, user_prompt)
        # Strip markdown fences if present
        raw_json = raw_json.strip().strip("```json").strip("```").strip()
        data = json.loads(raw_json)
        validated = self._output_schema()(**data)
        return validated.model_dump()