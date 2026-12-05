import openpyxl

from config.config import *


def read_excel(file_path=EXCEL_FILE, sheet_name=SHEET_NAME):
    # 打开excel文件
    workbook = openpyxl.load_workbook(file_path)

    # 选择表
    worksheet = workbook[sheet_name]

    data = []
    keys = [cell.value for cell in worksheet[2]]

    for row in worksheet.iter_rows(min_row=3,values_only=True):
        dict_data = dict(zip(keys,row))

        if dict_data["is_true"]:
            data.append(dict_data)
        # data.append(dict_data)

    workbook.close()

    return data


