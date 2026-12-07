import yaml
from pathlib import Path


def read_yaml(filename: str) -> dict:
    """
    读取 data 目录下的 YAML 文件
    :param filename: 文件名，例如 "posts_cases.yaml"
    :return: 解析后的字典
    """
    # 自动定位到项目根目录下的 data 文件夹
    file_path = Path(__file__).resolve().parent.parent / "data" / filename

    with open(file_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)