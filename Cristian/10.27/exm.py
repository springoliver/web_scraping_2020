import openpyxl
# my_path = "C:\Users\TP\Desktop\Book1.xlsx"
my_wb_obj = openpyxl.load_workbook("aapl.xlsx")
my_sheet_obj = my_wb_obj.active
print(my_sheet_obj.max_row)