import allure
import pytest

from common.data_util import read_yaml
from common.schema_validator import validate_json

CASES = read_yaml("todos_cases.yaml")

# 去查所有已经完成的任务
@allure.feature("待办事项模块")
@allure.story("过滤待办事项")
@pytest.mark.parametrize('case', CASES["todos_filter_cases"], ids=lambda c: c["case_id"])
def test_get_todos_by_status(todos_api, case):
    resp = todos_api.get_todos_by_status(case["completed_status"])

    assert resp.status_code == case["expected_status"], \
    f"状态码错误 | 请求： GET/todos/{case['completed_status']} | 实际: {resp.status_code} | 响应: {resp.text[:300]}"

    if case["expected_status"] == 200:
        body = resp.json()
        assert isinstance(body, list), f"响应必须是数组 | 实际类型: {type(body).__name__}"

        if case["expect_non_empty_list"]:
            assert len(body) > 0, "期望非空列表，但返回了空数组"
        else:
            assert len(body) == 0, f"期望空列表 | 实际返回 {len(body)} 条"

        # 用于遍历可迭代对象时同时获取元素的索引和值‌
        for index, item in enumerate(body):
            try:
                validate_json(item, "todo_schema.json")
            except Exception as exc:
                raise AssertionError(f"第 {index} 项 schema 校验失败 | 条目: {item} | 原因: {exc}") from exc

            # 这里的业务断言换成了 completed
            assert item["completed"] == case["expected_completed_value"], \
                f"completed 不匹配 | 期望: {case['expected_completed_value']} | 实际: {item['completed']} | 第 {index} 项"