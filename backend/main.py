from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import sys
sys.path.append('..')
from detector import CodeDetector

app = FastAPI(title="CodeCheck API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize detector
detector = CodeDetector(use_ml=False)  # 先用规则引擎，ML 后续加


class DetectRequest(BaseModel):
    code: str
    language: Optional[str] = "auto"
    include_features: Optional[bool] = True


class Feature(BaseModel):
    name: str
    score: int
    level: str


class DetectResponse(BaseModel):
    success: bool
    data: dict


@app.post("/api/v1/detect", response_model=DetectResponse)
async def detect(req: DetectRequest):
    try:
        result = detector.detect(req.code, req.language or "auto")
        return DetectResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
