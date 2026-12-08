import allure
import pytest

from api.comments_api import CommentsApi
from api.todos_api import TodosApi
from common.http_client import HttpClient
from api.posts_api import PostsApi

BASE_URL = "https://jsonplaceholder.typicode.com"
REQRES_BASE_URL = "https://reqres.in"


# 专门给 reqres 的客户端
@pytest.fixture(scope="session")
def reqres_client():
    return HttpClient(REQRES_BASE_URL, timeout=10)

# 真实的鉴权 fixture
@pytest.fixture(scope="session")
def real_token(reqres_client):
    """
    请求 reqres.in 登录接口，真实获取 Token
    """
    allure.step("全局初始化：请求 reqres.in 获取真实 Token")
    payload = {"email": "eve.holt@reqres.in", "password": "cityslicka"}

    resp = reqres_client.request("POST", "/api/login", json=payload)
    assert resp.status_code == 200, "获取 Token 失败"

    token = resp.json().get("token")
    # 将真实 Token 注入 reqres_client 的全局 Header 中
    reqres_client.session.headers.update({
        "Authorization": f"Bearer {token}"
    })
    print(f"\n 真实 Token 获取成功: {token}")
    return token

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