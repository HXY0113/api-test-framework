from common.http_client import HttpClient

class PostsApi:
    """**接口封装层 / API 层**"""
    def __init__(self, client: HttpClient):
        self.client = client

    def get_post(self, post_id: int):
        """获取单条帖子接口"""
        return self.client.request("GET", f"/posts/{post_id}")

    def get_posts(self):
        """获取帖子列表接口"""
        return self.client.request("GET", "/posts")

    def create_post(self, payload: dict):
        """新增帖子接口"""
        return self.client.request("POST", "/posts", json=payload)

    def put_post(self,post_id: int, payload: dict):
        """全量更新帖子 (PUT)"""
        return self.client.request("PUT", f"/posts/{post_id}", json=payload)

    def patch_post(self, post_id: int, payload: dict):
        """局部更新帖子 (PATCH)"""
        return self.client.request("PATCH", f"/posts/{post_id}", json=payload)

    def delete_post(self, post_id: int):
        """删除帖子"""
        return self.client.request("DELETE", f"/posts/{post_id}")

