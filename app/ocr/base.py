# app/ocr/base.py
from abc import ABC, abstractmethod
from PIL import Image

class OCREngine(ABC):
    """Strategy interface for OCR providers."""
    @abstractmethod
    def extract_text(self, image: Image.Image) -> str: ...

# app/ocr/tesseract_engine.py
import pytesseract
from app.core.logging import log_aspect

class TesseractEngine(OCREngine):
    @log_aspect("ocr.tesseract")
    def extract_text(self, image: Image.Image) -> str:
        return pytesseract.image_to_string(image, lang="eng")

# app/ocr/paddle_engine.py
from paddleocr import PaddleOCR
import numpy as np

class PaddleEngine(OCREngine):
    def __init__(self):
        self._ocr = PaddleOCR(use_angle_cls=True, lang="en", show_log=False)

    @log_aspect("ocr.paddle")
    def extract_text(self, image: Image.Image) -> str:
        img_array = np.array(image)
        result = self._ocr.ocr(img_array, cls=True)
        lines = [word[1][0] for line in result for word in line]
        return "\n".join(lines)