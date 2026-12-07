import json
from pathlib import Path
import jsonschema

# 自动定位schemas文件夹
SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schemas"

def load_schema(name: str) -> dict:
    """读取json文件，转成字典返回"""
    # with open自动关闭文件
    with open(SCHEMA_DIR / name, "r", encoding="utf-8") as f:
        return json.load(f)

def validate_json(data, schema_name: str):
    """定义校验函数: 检查data 是否符合格式要求"""
    schema = load_schema(schema_name)
    jsonschema.validate(instance=data, schema=schema)