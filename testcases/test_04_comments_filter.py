import allure
import pytest
from common.schema_validator import validate_json
from common.data_util import read_yaml

CASES = read_yaml("comments_cases.yaml")

@allure.feature("评论模块")
@allure.story("根据评论路径查询特定id帖子的所有评论")
# 根据评论路径查询特定id帖子的所有评论
@pytest.mark.parametrize("case", CASES["comments_by_post_cases"], ids=lambda c: c["case_id"])
def test_comments_filter_by_post(comments_api, case):
    resp = comments_api.get_comments_by_post(case["post_id"])

    # 先断言状态码
    assert resp.status_code == case["expected_status"], \
        f"状态码错误 | 请求: GET /comments?postId={case['post_id']} | 实际: {resp.status_code} | 响应: {resp.text[:300]}"

    if case["expected_status"] == 200:
        # 获取响应结果
        body = resp.json()

        assert isinstance(body, list), f"响应必须是数组 | 实际类型: {type(body).__name__}"

        if case["expect_non_empty_list"]:
            assert len(body) > 0, f"期望非空列表 | postId={case['post_id']} 返回了空数组"
        else:
            assert len(body) == 0, f"期望空列表 | postId={case['post_id']} 返回了 {len(body)} 条数据"

        # 同时遍历索引（第几个）和元素
        for index, item in enumerate(body):
            try:
                validate_json(item, "comment_schema.json")
            except Exception as exc:
                raise AssertionError(f"第 {index} 项 schema 校验失败 | 原因: {exc}") from exc

            assert item["postId"] == case["expected_post_id"], \
                f"postId 不匹配 | 期望: {case['expected_post_id']} | 实际: {item['postId']} | 第 {index} 项"
