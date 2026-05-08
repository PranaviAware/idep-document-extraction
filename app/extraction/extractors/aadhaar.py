from pydantic import BaseModel
from app.extraction.base import DocumentExtractor


class AadhaarSchema(BaseModel):
    name: str | None = None
    dob: str | None = None
    gender: str | None = None
    aadhaar_number: str | None = None
    address: str | None = None
    pincode: str | None = None


class AadhaarExtractor(DocumentExtractor):
    def doc_type(self) -> str:
        return "aadhaar"

    def _prompt_template(self) -> str:
        return "aadhaar.j2"

    def _output_schema(self):
        return AadhaarSchema