# import tabula
# file = "ss.pdf"
# table = tabula.read_pdf(file, pages=1, encoding="utf-8")
# table[0]
# print(table[0])
# col1 = 1
# col2 = 2
# row1 = 2
# row2 = 4
# rows = []
# tmp = []
# tabula.convert_into("ss.pdf", "ss.csv", pages=1)
# for index, row in enumerate(table[0], start=1):
#     if index >= row1 and index <= row2:
#         rows.append(row[col1-1:col2])
#     if index == row1:
#         tmp.append(row[col1+1:col2+2])
# print(tmp)

import camelot
file = "a.pdf"
tables = camelot.read_pdf(file, pages = "1-end")
# tables.export("foo.csv", f="csv", compress=True)
tables[0].parsing_report
tables[0].to_csv("tmp.csv")
# print(tables[0].df)
# col1 = 1
# col2 = 2
# row1 = 2
# row2 = 4
# rows = []
# tmp = []
# for index, row in enumerate(tables[0].df, start=1):
#     print(row)
#     if index >= row1 and index <= row2:
#         rows.append(row[col1-1:col2])
#     if index == row1:
#         tmp.append(row[col1+1:col2+2])
#     print(tmp)