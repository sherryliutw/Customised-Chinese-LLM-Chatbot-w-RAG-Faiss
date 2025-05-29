# FastAPI 負載測試腳本使用說明

這個腳本使用 Locust 框架對 FastAPI 應用進行負載測試，可以模擬 1 到 30 個用戶同時訪問 API 端點，並設定最長回應等待時間為 3 分鐘。

## 前置需求

- Python 3.6+
- Locust 庫 (`pip install locust`)
- 運行中的 FastAPI 服務

## 腳本說明

`locust_test.py` 包含以下功能：

- 模擬用戶對 API 端點的 GET 和 POST 請求
- 設定請求超時時間為 3 分鐘 (180 秒)
- 用戶等待時間設定為 1-5 秒
- 自動處理回應並記錄成功/失敗狀態

## 使用方法

1. **修改腳本中的 API 端點**

   請將腳本中的 `/api/endpoint` 替換為您實際的 API 端點路徑：
   
   ```python
   # 修改這些行
   with self.client.get("/api/endpoint", ...)  # 替換為您的 GET API 端點
   with self.client.post("/api/endpoint", ...)  # 替換為您的 POST API 端點
   ```

2. **調整請求參數**

   根據您的 API 需求，修改 POST 請求的 payload：
   
   ```python
   payload = {
       "key1": "value1",
       "key2": "value2"
       # 根據您的 API 需求調整
   }
   ```

3. **運行測試**

   在命令行中執行：
   
   ```bash
   locust -f locust_test.py --host=http://your-fastapi-server:port
   ```
   
   將 `http://your-fastapi-server:port` 替換為您的 FastAPI 服務地址。

4. **通過 Web 界面配置測試**

   - 打開瀏覽器訪問 http://localhost:8089
   - 設定用戶數量 (1-30)
   - 設定孵化率 (每秒啟動的用戶數)
   - 點擊「Start swarming」開始測試

## 測試結果解讀

Locust 提供的 Web 界面會顯示：

- 請求數量和失敗率
- 回應時間統計 (最小、最大、平均、中位數)
- 每秒請求數 (RPS)
- 圖表顯示測試過程中的性能變化

## 自定義選項

- **修改用戶行為**：調整 `wait_time` 參數可以改變用戶請求之間的等待時間
- **添加認證**：在 `on_start` 方法中實現登入邏輯，獲取 token
- **添加更多任務**：創建更多 `@task` 裝飾的方法來測試不同的 API 端點

## 注意事項

- 確保您的 FastAPI 服務能夠處理並發請求
- 在生產環境進行測試前，請先在測試環境中驗證
- 大規模測試可能會對服務器造成壓力，請謹慎設定用戶數量
