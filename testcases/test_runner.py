import pytest
import logging

from jinja2 import Template

from utils.allure_utils import allure_init
from utils.analyse_case import analyse_case
from utils.asserts import http_assert, jdbc_assert
from utils.excel_utils import read_excel
from utils.extractor import json_extractor, jdbc_extractor
from utils.send_request import send_http_request, send_jdbc_request


class TestRunner:

    data = read_excel()

    all = {}

    @pytest.mark.parametrize("case",data)
    def test_case(self, case):

        # 引用全局的all
        all = self.all

        # 根据all的值，渲染case
        case = eval(Template(str(case)).render(all))

        # 初始化allure报告
        allure_init(case)

        # 0.测试用例的描述信息日志
        logging.info(f"0.用例ID:{case['id']} 模块:{case['feature']} 场景:{case['story']} 标题:{case['title']}")


        # 核心步骤1：解析请求数据
        request_data = analyse_case(case)

        # 核心步骤2：发送请求，得到响应结果
        res = send_http_request(**request_data)

        # 核心步骤3：处理断言
        # assert res.json()["meta"]["msg"] == case["expected"]
        # http响应断言
        http_assert(case, res)

        # 数据库断言
        jdbc_assert(case)

        # 核心步骤4：提取
        # JSON提取
        json_extractor(case, all, res)

        # 数据库提取
        jdbc_extractor(case, all)





