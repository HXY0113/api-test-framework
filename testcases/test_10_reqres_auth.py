import pytest
import allure


@allure.feature("Reqres 鉴权模块")
@allure.story("用户登录")
def test_real_login(reqres_client):
    """
    测试正常的登录流程
    """
    # reqres_client 已经通过 fixture 获取了全局 Token 并注入 Header
    # 我们这里再单独测一次接口，验证登录接口本身的返回
    payload = {"email": "eve.holt@reqres.in", "password": "cityslicka"}
    resp = reqres_client.request("POST", "/api/login", json=payload)

    assert resp.status_code == 200
    body = resp.json()
    assert "token" in body
    assert isinstance(body["token"], str) and body["token"] != ""


@allure.feature("Reqres 鉴权模块")
@allure.story("用户登录异常路径")
def test_real_login_missing_password(reqres_client):
    """
    测试异常登录：缺少密码
    """
    payload = {"email": "eve.holt@reqres.in"}  # 故意不传密码
    resp = reqres_client.request("POST", "/api/login", json=payload)

    assert resp.status_code == 400
    body = resp.json()
    assert body["error"] == "Missing password"