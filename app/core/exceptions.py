class IDEPException(Exception):
    """Base exception for the platform."""
    def __init__(self, message: str, code: str = "IDEP_ERROR"):
        self.message = message
        self.code = code
        super().__init__(message)

class UnsupportedDocumentTypeError(IDEPException):
    def __init__(self, doc_type: str):
        super().__init__(f"Unsupported document type: {doc_type}", "UNSUPPORTED_DOC")

class OCRFailureError(IDEPException):
    def __init__(self, reason: str):
        super().__init__(f"OCR failed: {reason}", "OCR_FAILURE")

class LLMExtractionError(IDEPException):
    def __init__(self, reason: str):
        super().__init__(f"LLM extraction failed: {reason}", "LLM_FAILURE")

class DocumentStorageError(IDEPException):
    def __init__(self, reason: str):
        super().__init__(f"Storage error: {reason}", "STORAGE_ERROR")