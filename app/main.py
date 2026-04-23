from fastapi import FastAPI, HTTPException, Query
from typing import List
from app.models import LiuWeiResponse
from app.liuwei import predictor

app = FastAPI(
    title="ML API",
    description="return name and sex /getLiuWeiInfo",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "ML API is running", "endpoint": "/getLiuWeiInfo"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/getLiuWeiInfo", response_model=LiuWeiResponse)
def get_liu_wei_info(
    features: List[float] = Query(..., description="Tetest01xt")
):
    try:
        result = predictor.liuwei(features)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))