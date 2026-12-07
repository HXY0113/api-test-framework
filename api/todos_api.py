from common.http_client import HttpClient


class TodosApi:
    def __init__(self, client : HttpClient):
        self.client = client

    def get_todos_by_status(self, completed: bool):
        """带状态字段的过滤 /todos?completed=true"""
        return self.client.request("GET", "/todos", params ={"completed": completed})