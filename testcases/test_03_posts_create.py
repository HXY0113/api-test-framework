import allure
import pytest
from common.schema_validator import validate_json
from common.data_util import read_yaml

CASES = read_yaml("posts_cases.yaml")

@allure.feature("帖子模块")
@allure.story("新增帖子")
# 新增帖子
@pytest.mark.parametrize("case", CASES["create_post_cases"], ids=lambda c: c["case_id"])
def test_create_post(posts_api, case):
    resp = posts_api.create_post(case["payload"])

    assert resp.status_code == case["expected_status"], \
        f"状态码错误 | 请求体: {case['payload']} | 实际: {resp.status_code} | 响应: {resp.text[:300]}"

    if case["expected_status"] == 201:
        body = resp.json()

        if "abnormal" not in case["case_id"]:
            validate_json(body, "post_schema.json")

        assert body.get("userId") == case.get("expected_userId"), \
            f"userId 期望 {case.get('expected_userId')}，实际 {body.get('userId')}"

        assert body.get("title") == case.get("expected_title"), \
            f"title 期望 {case.get('expected_title')}，实际 {body.get('title')}"

        assert body.get("id") == case.get("expected_id"), \
            f"id 期望 {case.get('expected_id')}，实际 {body.get('id')}"