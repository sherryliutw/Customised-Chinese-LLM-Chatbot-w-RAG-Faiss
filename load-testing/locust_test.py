from locust import HttpUser, task, between
from typing import Dict, Any
import time
import json

class FastAPILoadTest(HttpUser):
    # 設定用戶等待時間
    wait_time = between(1, 5)  # 每個用戶執行任務之間等待1-5秒
    
    # 設定最長回應等待時間為3分鐘
    timeout = 180  # 秒
    
    def on_start(self):
        """
        用戶開始測試時執行的初始化操作
        可以在這裡設置登入、獲取token等操作
        """
        # 如果需要登入或獲取token，可以在這裡實現
        # self.token = self.get_token()
        pass
    
    @task(1)
    def get_api_endpoint(self):
        """
        測試GET請求的API端點
        """
        # 設置請求頭，如果需要認證可以在這裡添加
        headers = {
            "Content-Type": "application/json",
            # "Authorization": f"Bearer {self.token}"  # 如果需要認證
        }
        
        # 發送GET請求
        with self.client.get(
            "/api/endpoint",  # 替換為您的API端點路徑
            headers=headers,
            catch_response=True,
            timeout=self.timeout
        ) as response:
            self.process_response(response)
    
    @task(1)
    def post_api_endpoint(self):
        """
        測試POST請求的API端點
        """
        # 設置請求頭
        headers = {
            "Content-Type": "application/json",
            # "Authorization": f"Bearer {self.token}"  # 如果需要認證
        }
        
        # 設置請求體
        payload = {
            "key1": "value1",
            "key2": "value2"
            # 根據您的API需求調整
        }
        
        # 發送POST請求
        with self.client.post(
            "/api/endpoint",  # 替換為您的API端點路徑
            headers=headers,
            json=payload,
            catch_response=True,
            timeout=self.timeout
        ) as response:
            self.process_response(response)
    
    def process_response(self, response):
        """
        處理API回應
        """
        try:
            if response.status_code == 200:
                # 成功回應
                response.success()
            else:
                # 失敗回應
                response_data = response.text
                error_message = f"失敗狀態碼: {response.status_code}, 回應: {response_data}"
                response.failure(error_message)
        except json.JSONDecodeError:
            # JSON解析錯誤
            response.failure("回應不是有效的JSON格式")
        except Exception as e:
            # 其他錯誤
            response.failure(f"處理回應時發生錯誤: {str(e)}")


# 如果要直接從命令行運行，可以使用以下命令：
# locust -f locust_test.py --host=http://your-fastapi-server:port
# 然後在瀏覽器中訪問 http://localhost:8089 進行測試配置
