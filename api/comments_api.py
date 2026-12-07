from common.http_client import HttpClient


class CommentsApi:
    def __init__(self, client: HttpClient):
        self.client = client

    def get_comments_by_post(self, post_id: int):
        """GET 列表 + 查询参数过滤 /comments?postId=1"""
        return self.client.request("GET", "/comments", params={"postId": post_id})

    def get_comments_by_nested_route(self, post_id: int):
        """嵌套路由 /posts/1/comments"""
        return self.client.request("GET", f"/posts/{post_id}/comments")


    """PUT / PATCH 模拟更新 PUT /posts/1、PATCH /posts/1"""
    """DELETE 模拟删除 DELETE /posts/1"""
    """GET /users 与列表结构"""
    """组合场景：GET 列表拿一个 id → GET 该 id 的单资源"""