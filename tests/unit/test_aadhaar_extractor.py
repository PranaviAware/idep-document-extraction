# tests/unit/test_aadhaar_extractor.py
import pytest
from unittest.mock import AsyncMock
from app.extraction.extractors.aadhaar import AadhaarExtractor

@pytest.mark.asyncio
async def test_aadhaar_extraction():
    mock_llm = AsyncMock()
    mock_llm.complete.return_value = '{"name":"Rahul Sharma","dob":"01/01/1990","gender":"Male","aadhaar_number":"1234 5678 9012","address":"123 MG Road","pincode":"411001"}'
    
    extractor = AadhaarExtractor(llm_client=mock_llm)
    result = await extractor.extract("sample aadhaar text")
    
    assert result["name"] == "Rahul Sharma"
    assert result["aadhaar_number"] == "1234 5678 9012"