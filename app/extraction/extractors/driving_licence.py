from pydantic import BaseModel
from app.extraction.base import DocumentExtractor


class DrivingLicenceSchema(BaseModel):
    name: str | None = None
    dob: str | None = None
    licence_number: str | None = None
    issue_date: str | None = None
    expiry_date: str | None = None
    address: str | None = None
    vehicle_class: str | None = None


class DrivingLicenceExtractor(DocumentExtractor):
    def doc_type(self) -> str:
        return "driving_licence"

    def _prompt_template(self) -> str:
        return "driving_licence.j2"

    def _output_schema(self):
        return DrivingLicenceSchema