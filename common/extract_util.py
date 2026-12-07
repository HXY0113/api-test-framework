from jsonpath import jsonpath

# 提取工具类
def extract_by_jsonpath(data: dict, expr: str):
    """
    使用 JSONPath 从字典/列表中提取数据
    :param data: 原始数据 (dict 或 list)
    :param expr: JSONPath 表达式，例如 "$.id" 或 "$[0].id"
    :return: 提取到的第一个值，如果没有找到则返回 None
    """
    # jsonpath 返回的永远是一个列表，比如 [1, 2, 3]
    result = jsonpath(data, expr)
    if result:
        return result[0]  # 我们通常只需要第一个匹配的值
    return None