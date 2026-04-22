import os
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
import logging

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self):
        self.base_url = "https://testnet.binancefuture.com"
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("API credentials missing. Please check .env file.")
            raise ValueError("API keys missing from environment.")

    def _generate_signature(self, query_string):
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def get_server_time(self):
        """Fetches the exact server time from Binance to prevent timestamp errors."""
        try:
            response = requests.get(f"{self.base_url}/fapi/v1/time")
            response.raise_for_status()
            return response.json()['serverTime']
        except Exception as e:
            logger.warning(f"Could not fetch server time, falling back to local time: {e}")
            return int(time.time() * 1000)

    def send_signed_request(self, method, endpoint, payload=None):
        if payload is None:
            payload = {}
        
        # Binance requires a timestamp for security
        # Using the actual server time and a 10s recvWindow to prevent -1021 errors
        payload['timestamp'] = self.get_server_time()
        payload['recvWindow'] = 10000
        
        query_string = urlencode(payload)
        signature = self._generate_signature(query_string)
        url = f"{self.base_url}{endpoint}?{query_string}&signature={signature}"

        headers = {
            'X-MBX-APIKEY': self.api_key
        }

        logger.info(f"API Request: {method} {endpoint} | Payload: {payload}")
        
        try:
            response = requests.request(method, url, headers=headers)
            response_data = response.json()
            
            if response.status_code != 200:
                logger.error(f"API Error Response: {response_data}")
                response.raise_for_status()
                
            logger.info(f"API Response: {response_data}")
            return response_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Network Failure: {e}")
            raise