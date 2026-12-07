# run.py
import subprocess
import sys


def run_tests():
    print("1. 开始执行自动化测试...")
    # 因为我们在 pytest.ini 里配了 addopts，这里直接调 pytest 就行
    # sys.executable 确保使用的是当前的 Python 环境
    result = subprocess.run([sys.executable, "-m", "pytest"], check=False)

    # 无论测试成功还是失败，都要生成报告
    print("2. 开始生成 Allure 测试报告...")
    # 执行 allure generate 命令，将中间结果转为 html 报告
    subprocess.run([
        "allure", "generate",
        "./allure-results",
        "-o", "./reports/allure-report",  # 输出到 reports 目录
        "--clean"  # 每次生成前清空旧的 HTML
    ], check=False)

    print("流程结束！请打开 ./reports/allure-report/index.html 查看报告")


if __name__ == "__main__":
    run_tests()