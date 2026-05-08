from pydantic import BaseModel
from app.extraction.base import DocumentExtractor


class PassportSchema(BaseModel):
    surname: str | None = None
    given_names: str | None = None
    nationality: str | None = None
    dob: str | None = None
    passport_number: str | None = None
    issue_date: str | None = None
    expiry_date: str | None = None
    place_of_birth: str | None = None


class PassportExtractor(DocumentExtractor):
    def doc_type(self) -> str:
        return "passport"

    def _prompt_template(self) -> str:
        return "passport.j2"

    def _output_schema(self):
        return PassportSchema