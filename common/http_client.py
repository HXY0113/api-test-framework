import logging
import json
import requests

logger = logging.getLogger(__name__)

class HttpClient:
    """统一请求层"""
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/") # rstrip("/")去掉最右边的/
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}" # lstrip('/')去掉最左边的/
        kwargs.setdefault("timeout", self.timeout)

        # 格式化打印请求信息
        req_json = kwargs.get("json") or kwargs.get("data")
        logger.info(f"请求: {method.upper()} {url}")
        if req_json:
            logger.info(f"请求体: {json.dumps(req_json, ensure_ascii=False)}")

        try:
            resp = self.session.request(method.upper(), url, **kwargs)
        except requests.RequestException as exc:
            logger.error(f"请求异常: {method.upper()} {url} | 错误: {exc}")
            raise

        # 格式化打印响应信息
        logger.info(f"响应状态: {resp.status_code}")
        try:
            # 尝试把响应体格式化为JSON打印，如果报错就原样打印
            logger.info(f"响应体: {json.dumps(resp.json(), ensure_ascii=False)}")
        except ValueError:
            logger.info(f"响应体: {resp.text[:500]}")

        return resp