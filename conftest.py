import pytest

from api.comments_api import CommentsApi
from api.todos_api import TodosApi
from common.http_client import HttpClient
from api.posts_api import PostsApi

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="session") # 作用域:整个测试会话
def client():
    return HttpClient(BASE_URL, timeout=10)

@pytest.fixture(scope="session")
def posts_api(client):
    return PostsApi(client)

@pytest.fixture(scope="session")
def comments_api(client):
    return CommentsApi(client)

@pytest.fixture(scope="session")
def todos_api(client):
    return TodosApi(client)