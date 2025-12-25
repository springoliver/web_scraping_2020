import tabula
from PyQt5.QtWidgets import *
import sys
import csv 
import pandas as pd
import os
import openpyxl
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows

class App(QWidget):

    def __init__(self):
        super().__init__()
        
        self.initUI()
        
    def initUI(self):
        grid = QGridLayout()
        grid.setSpacing(10)

        self.lbl_inputfile = QLabel('input file: ', self)
        grid.addWidget(self.lbl_inputfile, 0, 0, 1, 1)
        self.le_inputfile = QLineEdit(self)
        self.le_inputfile.setPlaceholderText('file name(.pdf)')
        grid.addWidget(self.le_inputfile, 0, 1, 1, 3)

        self.lbl_outfile = QLabel('output file: ', self)
        grid.addWidget(self.lbl_outfile, 3, 0, 1, 1)
        self.le_outfile = QLineEdit(self)
        self.le_outfile.setPlaceholderText('file name')
        grid.addWidget(self.le_outfile, 3, 1, 1, 3)

        self.btn_ok = QPushButton('OK', self)
        self.btn_ok.clicked.connect(self.ok)
        grid.addWidget(self.btn_ok, 4, 2, 1, 1)

        self.setWindowTitle("csv convert")
        self.setLayout(grid)
        self.setContentsMargins(20, 20, 20, 20)
        self.setGeometry(300, 300, 400, 200)
        self.show()

    def ok(self):
        # tabula.environment_info()
        filename = self.le_inputfile.text()
        tabula.convert_into(filename, "tmp.csv", pages=1)
        filename = "tmp.csv"
        rows = [] 
        
        col1 = 1
        col2 = 2
        row1 = 1
        row2 = 3
        with open(filename, 'r') as csvfile: 
            csvreader = csv.reader(csvfile) 
            next(csvreader) 
            tmp = []
            for index, row in enumerate(csvreader, start=1):
                if index >= row1 and index <= row2:
                    rows.append(row[col1-1:col2])
                if index == row1:
                    tmp.append(row[col1+1:col2+2])
        
        writerow = []
        row_num = len(rows)
        if row_num != 0:
            col_num = len(rows[0])
        else:
            col_num = 0
        writefield = []

        gap = []
        for y in range(row_num+1):
            gap.append('col')
        writefield.append(gap)
        print(writefield)

        for x in range(col_num):
            if x == 1:
                new = []
                for y in range(row_num+1):
                    if y < row_num:
                        new.append(rows[y][x])
                    if y == row_num:
                        new.append(tmp[0][x])
                writerow.append(new)
        filename = self.le_outfile.text() + ".xlsx"
        if os.path.exists(filename):

            df = pd.DataFrame(writerow, columns = writefield)
            book = load_workbook(filename)
            sheet = book.active
            for row in dataframe_to_rows(df, index=False, header=False):
                sheet.append(row)
            book.save(filename)
        else :
            df = pd.DataFrame(writerow, columns = writefield)
            df.to_excel(filename, index=False, header=False, encoding='utf-8')
        
        if os.path.exists("tmp.csv"):
            os.remove("tmp.csv")
    
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())

