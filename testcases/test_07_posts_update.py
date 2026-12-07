import allure
import pytest

from common.data_util import read_yaml
from common.schema_validator import validate_json

CASES = read_yaml("posts_cases.yaml")

@allure.feature("帖子模块")
@allure.story("更新帖子")
@pytest.mark.parametrize("case", CASES["update_post_cases"], ids=lambda c: c["case_id"])
def test_update_post(posts_api, case):
    method = case["method"]
    post_id = case["post_id"]
    payload = case["payload"]

    # 1. 根据 YAML 里的 method 字段路由到不同方法
    if method == "put":
        resp = posts_api.put_post(post_id, payload)
    elif method == "patch":
        resp = posts_api.patch_post(post_id, payload)
    else:
        raise ValueError(f"不支持的请求方法: {method}")

    # 2. 状态码断言
    assert resp.status_code == case["expected_status"], \
        f"状态码错误 | 期望: {case['expected_status']} | 实际: {resp.status_code}"

    body = resp.json()
    validate_json(body, "post_schema.json")

    # 4. 业务字段断言（核心：修改是否生效）
    assert body["title"] == case["expected_title"], \
        f"修改未生效 | 期望 title: {case['expected_title']} | 实际: {body['title']}"

    # 5. 区分 PUT 和 PATCH 的特性断言
    if case["check_body"]:
        # 如果是 PUT，因为我们传了 body，所以返回的 body 必须是新内容
        assert body["body"] == payload["body"], \
            f"PUT 全量更新 body 失败 | 期望: {payload['body']} | 实际: {body['body']}"
    else:
        # 如果是 PATCH，我们没传 body，所以真实业务下 body 不应被清空（这里 JSONPlaceholder 是 mock，我们只断言它不报错即可）
        pass
