# FastAPI 測試應用程式使用說明

這是一個簡單的 FastAPI 應用程式，專為配合 Locust 負載測試而設計。應用程式提供了 GET 和 POST 端點，完全符合 `locust_test.py` 腳本的測試需求。

## 安裝需求

在運行應用程式前，請確保您已安裝必要的套件：

```bash
pip install fastapi uvicorn
```

## 啟動應用程式

1. 將 `main.py` 檔案保存到您的電腦上
2. 在命令行中執行：

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

應用程式將在 http://localhost:8000 啟動

## API 端點說明

應用程式提供以下端點：

1. **GET /api/endpoint**
   - 回傳 JSON 格式資料
   - 模擬 0.1-0.5 秒的處理時間
   - 回應範例：
     ```json
     {
       "status": "success",
       "message": "GET 請求成功",
       "data": {
         "timestamp": 1748472736.473,
         "processing_time": 0.13,
         "random_value": 81
       }
     }
     ```

2. **POST /api/endpoint**
   - 接收 JSON 格式請求體，需包含 key1 和 key2 欄位
   - 模擬 0.2-1.0 秒的處理時間
   - 請求範例：
     ```json
     {
       "key1": "value1",
       "key2": "value2"
     }
     ```
   - 回應範例：
     ```json
     {
       "status": "success",
       "message": "POST 請求成功",
       "data": {
         "received": {
           "key1": "value1",
           "key2": "value2"
         },
         "timestamp": 1748472744.746,
         "processing_time": 0.815
       }
     }
     ```

## 與 Locust 結合使用

1. 啟動 FastAPI 應用程式
2. 在另一個命令行視窗中，使用之前的 `locust_test.py` 進行測試：

```bash
locust -f locust_test.py --host=http://localhost:8000
```

3. 打開瀏覽器訪問 http://localhost:8089 配置並啟動測試

## 自定義選項

- 修改 `processing_time` 參數可調整模擬處理延遲
- 添加更多端點或修改回應格式以測試不同場景
- 調整 `random.randint` 範圍以模擬不同的資料變化
