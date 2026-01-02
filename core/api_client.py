import requests
from core.config import Config

class ApiClient:
    def __init__(self):
        self.base_url = Config.BASE_URL

    def post(self, endpoint, payload=None):
        return requests.post(f"{self.base_url}{endpoint}", json=payload)

    def get(self, endpoint):
        return requests.get(f"{self.base_url}{endpoint}")
