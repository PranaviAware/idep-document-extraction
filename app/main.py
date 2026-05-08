from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.api.routes import document, health
from app.core.exceptions import IDEPException

app = FastAPI(
    title="IDEP - Intelligent Document Extraction Platform",
    description="Extract structured data from Aadhaar, Passport, Driving Licence, and Invoices",
    version="1.0.0",
)

app.include_router(document.router)
app.include_router(health.router)

@app.exception_handler(IDEPException)
async def idep_exception_handler(request: Request, exc: IDEPException):
    return JSONResponse(
        status_code=422,
        content={"code": exc.code, "message": exc.message},
    )

@app.get("/")
async def root():
    return {"message": "IDEP API is running", "docs": "/docs"}