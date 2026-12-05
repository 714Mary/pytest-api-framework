# Pytest API Framework

基于 pytest 的数据驱动接口自动化测试框架。

## 技术栈

pytest + requests + allure

## 目录结构
- `config/config.py` — 通用配置，接口基准地址等
- `config/local_config.py` — 本地敏感配置（数据库密码，已加入 .gitignore）
- `data/测试用例.xlsx` — Excel 格式测试用例
- `run.py` — 一键运行入口


## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置数据库密码（创建 config/local_config.py）
# DB_HOST / DB_PORT / DB_NAME / DB_USER / DB_PASSWORD

# 3. 运行测试
python run.py

# 4. 查看报告：浏览器打开 report/allure_report/index.html
```

## Excel 用例字段

| 字段 | 说明 |
|------|------|
| feature / story / title | Allure 模块 / 场景 / 标题 |
| is_true | 是否执行 |
| method + path | 请求方法 + 路径 |
| headers / params / json | 请求参数 |
| check + expected | HTTP 断言（支持 jsonpath） |
| jsonExData | JSON 响应提取（用例关联） |
| sql_check + sql_expected | 数据库断言 |
| sqlExData | 数据库提取 |
