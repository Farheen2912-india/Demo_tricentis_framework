import openpyxl

def get_data():
    workbook = openpyxl.load_workbook("C://Users//HP//PycharmProjects//selenium_E26//Demo_Tricentis_Frameworks//test_data//login_data.xlsx")
    worksheet = workbook["Sheet1"]

    data = []

    for row in worksheet.iter_rows(min_row=2, values_only=True):
        data.append(row)

    return data

