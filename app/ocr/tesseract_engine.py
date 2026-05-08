import pytesseract
from PIL import Image
from app.ocr.base import OCREngine
from app.core.logging import log_aspect


class TesseractEngine(OCREngine):
    @log_aspect("ocr.tesseract")
    def extract_text(self, image: Image.Image) -> str:
        return pytesseract.image_to_string(image, lang="eng")