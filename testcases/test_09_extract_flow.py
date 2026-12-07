import allure
import pytest

from common.data_util import read_yaml
from common.extract_util import extract_by_jsonpath
from common.schema_validator import validate_json

CASES = read_yaml("extract_cases.yaml")

@allure.feature("业务串联流程")
@allure.story("提取列表 ID 并查询详情")
@pytest.mark.parametrize("case", CASES["extract_cases"], ids=lambda c: c["case_id"])
def test_extract_id_and_get_detail(posts_api, case):
    # 第一步：调用列表接口
    allure.step("1. 获取帖子列表")
    resp_list = posts_api.get_posts()
    assert resp_list.status_code == 200, "获取列表失败"
    list_body = resp_list.json()

    # 第二步：使用 JSONPath 提取某个帖子的 ID
    allure.step("2. 使用 JSONPath 提取目标 ID")
    json_path_expr = case["json_path"]  # 即 "$.[2].id"
    extracted_id = extract_by_jsonpath(list_body, json_path_expr)

    # 断言提取成功
    assert extracted_id is not None, f"提取失败，表达式: {json_path_expr}"
    print(f"\n成功提取到 ID: {extracted_id}")

    # 第三步：用提取到的 ID 去查详情（上下游传值！）
    allure.step("3. 用提取的 ID 查询详情")
    resp_detail = posts_api.get_post(extracted_id)
    assert resp_detail.status_code == 200, "获取详情失败"
    detail_body = resp_detail.json()

    # 第四步：验证详情数据
    allure.step("4. 断言详情数据是否与列表一致")
    validate_json(detail_body, "post_schema.json")

    # 验证传递的 ID 是准确的
    assert detail_body["id"] == extracted_id, "详情接口返回的 ID 与请求不一致"

    # （进阶）验证列表里的标题和详情里的标题一致
    # 从列表中提取该 ID 对应的标题
    expected_title = extract_by_jsonpath(list_body, f"$.[?(@.id == {extracted_id})].title")
    assert detail_body["title"] == expected_title, \
        f"标题不匹配 | 列表里的标题: {expected_title} | 详情里的标题: {detail_body['title']}"
