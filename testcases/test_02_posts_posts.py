import allure
import pytest
from common.schema_validator import validate_json
from common.data_util import read_yaml

CASES = read_yaml("posts_cases.yaml")

@allure.feature("帖子模块")
@allure.story("查询帖子")
# 获取所有帖子
@pytest.mark.parametrize("case", CASES["get_posts_cases"], ids=lambda c: c["case_id"])
def test_get_posts(posts_api, case):
    resp = posts_api.get_posts()

    # 第一层：状态码
    assert resp.status_code == case["expected_status"], \
        f"状态码错误 | 请求: GET /posts/{case['post_id']} | 实际: {resp.status_code} | 响应: {resp.text[:300]}"

    if case["expected_status"] == 200:
        body = resp.json()

        # 第二层：响应必须是数组
        assert isinstance(body, list), \
            f"响应必须是数组 | 实际类型: {type(body).__name__} | 响应: {resp.text[:300]}"

        # 第三层：数量
        assert len(body) == case["expected_count"], \
            f"列表长度不匹配 | 期望: {case['expected_count']} | 实际: {len(body)}"

        # 第四层：每一项都符合 post_schema
        for index, item in enumerate(body): # enumerate(body)：同时拿到下标index，数组里的元素item
            try:
                validate_json(item, "post_schema.json")
            except Exception as exc:
                raise AssertionError(f"第 {index} 项 schema 校验失败 | 条目: {item} | 原因: {exc}") from exc