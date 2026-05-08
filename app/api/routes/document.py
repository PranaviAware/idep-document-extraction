from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from app.services.extraction_service import ExtractionService
from app.api.dependencies import get_extraction_service
from app.core.exceptions import IDEPException

router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("/upload")
async def upload_and_extract(
    file: UploadFile = File(...),
    doc_type: str = Form(...),
    service: ExtractionService = Depends(get_extraction_service),
):
    try:
        contents = await file.read()
        result = await service.process(contents, file.filename, doc_type)
        return {
            "id": str(result.id),
            "status": result.status,
            "fields": result.extracted_fields,
        }
    except IDEPException as e:
        raise HTTPException(status_code=422, detail={"code": e.code, "message": e.message})
    except Exception as e:
        raise HTTPException(status_code=500, detail={"code": "INTERNAL_ERROR", "message": str(e)})

@router.get("/")
async def list_documents(
    service: ExtractionService = Depends(get_extraction_service),
):
    docs = await service.repo.list_all()
    return [
        {
            "id": str(d.id),
            "filename": d.filename,
            "doc_type": d.doc_type,
            "status": d.status,
        }
        for d in docs
    ]