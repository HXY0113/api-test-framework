import allure
import pytest
from common.schema_validator import validate_json
from common.data_util import read_yaml

CASES = read_yaml("posts_cases.yaml")

@allure.feature("帖子模块")
@allure.story("查询帖子")
# 获取指定ID的单条帖子
@pytest.mark.parametrize("case", CASES["get_post_cases"], ids=lambda c: c["case_id"])
def test_get_single_post(posts_api, case):
    resp = posts_api.get_post(case["post_id"])

    # 先断言状态码
    assert resp.status_code == case["expected_status"], \
        f"状态码错误 | 请求: GET /posts/{case['post_id']} | 实际: {resp.status_code} | 响应: {resp.text[:300]}"

    # 获取响应结果
    if case["expected_status"] == 200:
        body = resp.json()

        # 第二层：JSON Schema
        validate_json(body, "post_schema.json")

        # 第三层：业务字段
        assert body["id"] == case["expected_id"], \
            f"id 不匹配 | 期望: {case['expected_id']} | 实际: {body['id']}"
        if case.get("assert_title_not_empty"):
            assert body["title"].strip() != "", "title 不应为空"

# allure serve ./allure-results