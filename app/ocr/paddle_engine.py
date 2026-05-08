from PIL import Image
from app.ocr.base import OCREngine


class PaddleEngine(OCREngine):

    def extract_text(
        self,
        image: Image.Image,
    ) -> str:
        raise NotImplementedError(
            "Paddle OCR integration not implemented yet."
        )