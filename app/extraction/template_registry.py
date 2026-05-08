from app.extraction.base import DocumentExtractor
from app.core.exceptions import UnsupportedDocumentTypeError


class ExtractorRegistry:
    def __init__(self):
        self._registry: dict[str, type[DocumentExtractor]] = {}

    def register(self, extractor_class: type[DocumentExtractor]):
        dummy = object.__new__(extractor_class)
        key = extractor_class.doc_type(dummy)
        self._registry[key] = extractor_class
        return extractor_class

    def get(self, doc_type: str, llm_client) -> DocumentExtractor:
        if doc_type not in self._registry:
            raise UnsupportedDocumentTypeError(doc_type)
        return self._registry[doc_type](llm_client)

    def supported_types(self) -> list[str]:
        return list(self._registry.keys())


registry = ExtractorRegistry()

# Auto-register all extractors here
from app.extraction.extractors.aadhaar import AadhaarExtractor
from app.extraction.extractors.driving_licence import DrivingLicenceExtractor
from app.extraction.extractors.passport import PassportExtractor
from app.extraction.extractors.invoice import InvoiceExtractor

registry.register(AadhaarExtractor)
registry.register(DrivingLicenceExtractor)
registry.register(PassportExtractor)
registry.register(InvoiceExtractor)