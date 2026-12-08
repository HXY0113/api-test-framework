import allure
import pytest

from common.data_util import read_yaml

CASES = read_yaml("posts_cases.yaml")

@allure.feature("帖子模块")
@allure.story("删除帖子")
@pytest.mark.parametrize("case", CASES["delete_post_cases"], ids=lambda c: c["case_id"])
def test_delete_post(posts_api, case):
    resp = posts_api.delete_post(case["post_id"])

    # 1. 状态码断言
    assert resp.status_code == case["expected_status"], \
        f"删除失败 | 请求: DELETE /posts/{case['post_id']} | 实际状态码: {resp.status_code}"

    # 2. 响应体结构断言
    # 删除成功后，大多数系统会返回 {}（空字典）。
    body = resp.json()
    assert isinstance(body, dict), "删除接口的响应体应该是一个字典（对象）"

    # 3. 记录测试边界
    # 因为这是 Mock 接口，删了也不会真删，所以我们在这里加一个 Allure 附件说明。
    allure.attach(
        "注意：JSONPlaceholder 为 Mock 服务，不会真正持久化删除。真实业务需增加‘删除后再次查询应返回 404’的断言。",
        name="测试边界说明",
        attachment_type=allure.attachment_type.TEXT
    )