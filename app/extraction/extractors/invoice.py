from pydantic import BaseModel
from app.extraction.base import DocumentExtractor


class InvoiceSchema(BaseModel):
    invoice_number: str | None = None
    invoice_date: str | None = None
    vendor_name: str | None = None
    vendor_address: str | None = None
    customer_name: str | None = None
    customer_address: str | None = None
    total_amount: str | None = None
    tax_amount: str | None = None
    currency: str | None = None


class InvoiceExtractor(DocumentExtractor):
    def doc_type(self) -> str:
        return "invoice"

    def _prompt_template(self) -> str:
        return "invoice.j2"

    def _output_schema(self):
        return InvoiceSchema