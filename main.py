from fastapi import FastAPI, Request
from pydantic import BaseModel
import random
import time
import uvicorn

app = FastAPI(title="FastAPI 測試應用程式", description="提供用於 Locust 負載測試的 API 端點")

class PostRequest(BaseModel):
    key1: str
    key2: str

@app.get("/api/endpoint")
async def get_endpoint():
    """
    GET 端點，回傳簡單的 JSON 資料
    模擬處理時間: 0.1-0.5 秒
    """
    # 模擬處理時間
    processing_time = random.uniform(0.1, 0.5)
    time.sleep(processing_time)
    
    return {
        "status": "success",
        "message": "GET 請求成功",
        "data": {
            "timestamp": time.time(),
            "processing_time": processing_time,
            "random_value": random.randint(1, 100)
        }
    }

@app.post("/api/endpoint")
async def post_endpoint(request: PostRequest):
    """
    POST 端點，接收 JSON 資料並回傳處理結果
    模擬處理時間: 0.2-1.0 秒
    """
    # 模擬處理時間
    processing_time = random.uniform(0.2, 1.0)
    time.sleep(processing_time)
    
    return {
        "status": "success",
        "message": "POST 請求成功",
        "data": {
            "received": {
                "key1": request.key1,
                "key2": request.key2
            },
            "timestamp": time.time(),
            "processing_time": processing_time
        }
    }

@app.get("/")
async def root():
    """
    根路徑，提供簡單的歡迎訊息
    """
    return {
        "message": "歡迎使用 FastAPI 測試應用程式",
        "endpoints": {
            "GET /api/endpoint": "用於測試 GET 請求",
            "POST /api/endpoint": "用於測試 POST 請求"
        }
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
