import logging

import allure
import jsonpath

from utils.send_request import send_jdbc_request


def _is_valid_json(res):
    try:
        res.json()
        return True
    except Exception:
        return False


@allure.step("3.HTTP响应断言")
def http_assert(case, res):
    # 响应不是 JSON（比如 401 空响应），退化成状态码断言或包含断言
    if not _is_valid_json(res):
        logging.info(f"3.HTTP响应不是有效JSON，状态码={res.status_code}，响应文本='{res.text}'")
        if isinstance(case["expected"], int):
            logging.info(f"3.HTTP响应断言: 状态码({res.status_code}) == 预期({case['expected']})")
            assert res.status_code == case["expected"]
        else:
            assert case["expected"] in res.text
        return

    if case["check"]:
        matches = jsonpath.jsonpath(res.json(), case["check"])
        if matches is False:
            logging.error(f"JSONPath '{case['check']}' 未匹配到任何内容，响应: {res.text}")
            assert False, f"JSONPath '{case['check']}' 未匹配到任何内容"
        result = matches[0]
        logging.info(f"3.HTTP响应断言内容: 实际结果({result}) == 预期结果({case['expected']})")
        assert result == case["expected"]
    else:
        logging.info(f"3.HTTP响应断言内容: 预期结果({case['expected']}) in 实际结果({res.text})")
        assert case["expected"] in res.text


def jdbc_assert(case):
    if case["sql_check"] and case["sql_expected"]:
        with allure.step("3.JDBC响应断言"):
            result = send_jdbc_request(case["sql_check"])
            logging.info(f"3.JDBC响应断言内容: 实际结果({result}) == 预期结果({case['sql_expected']})")
            assert result == case["sql_expected"]

