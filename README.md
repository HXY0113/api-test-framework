# API Automation Test Framework (接口自动化测试框架)

基于 **Python + Pytest + Requests + Allure** 搭建的分层接口自动化测试框架，专为 RESTful API 设计。本项目以 JSONPlaceholder 与 Reqres.in 公开 API 为被测系统，实现了从单接口测试到业务流上下游传值，再到 CI/CD 持续集成的完整闭环。

##  技术栈
- **核心框架**：Python 3.10+, Pytest
- **网络请求**：Requests (Session 会话保持、统一 Header 注入)
- **数据驱动**：PyYAML (数据与代码分离)
- **断言校验**：jsonschema (结构校验) + 业务字段深度断言
- **测试报告**：Allure Report (可视化报告、请求/响应日志留存)
- **持续集成**：GitHub Actions (Push 自动触发、报告归档)
- **插件支持**：pytest-rerunfailures (网络波动失败重试)

##  框架分层设计
```text
├── api/            # 接口封装层，按业务模块定义接口方法（如 PostsApi, AuthApi）
├── common/         # 公共工具层
│   ├── http_client.py    # 统一请求封装（超时、日志记录、Token注入、异常捕获）
│   ├── data_util.py      # YAML 数据读取工具
│   ├── schema_validator.py # JSON Schema 校验工具
│   └── extract_util.py   # JSONPath 提取工具（用于上下游参数传递）
├── data/           # 数据层，存放 YAML 测试用例数据
├── schemas/        # 契约层，存放 JSON Schema 校验规则
├── testcases/      # 用例层，只写测试逻辑与断言，不含底层请求细节
├── conftest.py     # Pytest 全局夹具（Fixture），管理环境与鉴权 Token 注入
├── pytest.ini      # Pytest 配置文件（日志配置、重试机制）
├── run.py          # 统一执行入口（一键跑测试 + 生成报告）
└── .github/        # CI/CD 配置目录（GitHub Actions 流水线）
```

##  框架核心亮点
1. **统一请求封装与鉴权注入**：基于 `requests.Session` 封装 `HttpClient`。在 `conftest.py` 中通过全局 Fixture 获取真实 Token，自动 `update` 到 Session 的 Header 中，后续请求无需手动传参，彻底解决鉴权关联问题。
2. **多源数据驱动**：测试数据全面剥离至 YAML 文件，结合 @pytest.mark.parametrize，一套代码可跑通冒烟、正常、异常（缺字段、类型错）、边界值等多组场景。
3. **多层断言体系**：突破单一状态码断言。采用“状态码 + JSON Schema 结构校验 + 业务字段比对”三层断言链，并针对异常场景做了防 KeyError 崩溃处理（dict.get()）。
4. **上下游传值（JSONPath）**：模拟真实业务流，通过 jsonpath 从上游接口响应中提取动态 ID，传递给下游详情接口，并交叉验证数据一致性。
5. **CI/CD 自动回归**：配置 GitHub Actions 流水线，代码 Push 后自动拉起云端环境，执行全量用例，自动安装 Allure 命令行并生成 HTML 可视化测试报告作为 Artifact 归档。
6. **全链路日志记录**：请求体、响应体、请求头通过 logging 模块格式化输出至控制台及 logs/test.log，用例失败可瞬间定位复现。

##  快速开始
1. 安装依赖
```bash
pip install -r requirements.txt
```
2. 运行全量测试并生成报告
```bash
# 方式一：直接使用 pytest 运行
pytest
# 方式二：使用统一入口脚本（自动生成 HTML 报告）
python run.py
```
3. 查看 Allure 报告
```bash
allure serve ./allure-results
```

##  踩坑记录 & 设计思考
- **测试环境隔离**：被测系统（JSONPlaceholder）未做业务校验，传错参数仍返回 201。框架因此设计了异常用例的专属断言逻辑，跳过 Schema 校验，验证其“宽容度”。
- **CI 环境网络波动**：由于云端 IP 访问公共 Mock 接口易触发防火墙拦截，框架引入 pytest-rerunfailures 插件实现失败重试，提升自动化流水线稳定性。