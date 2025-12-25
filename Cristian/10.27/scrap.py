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
        self.le_inputfile.setPlaceholderText('file name(.csv)')
        grid.addWidget(self.le_inputfile, 0, 1, 1, 3)

        self.lbl_row1 = QLabel('row1: ', self)
        grid.addWidget(self.lbl_row1, 1, 0, 1, 1)
        self.le_row1 = QLineEdit(self)
        self.le_row1.setPlaceholderText('number')
        grid.addWidget(self.le_row1, 1, 1, 1, 1)

        self.lbl_row2 = QLabel('row2: ', self)
        grid.addWidget(self.lbl_row2, 1, 3, 1, 1)
        self.le_row2 = QLineEdit(self)
        self.le_row2.setPlaceholderText('number')
        grid.addWidget(self.le_row2, 1, 4, 1, 1)

        self.lbl_col1 = QLabel('col1: ', self)
        grid.addWidget(self.lbl_col1, 2, 0, 1, 1)
        self.le_col1 = QLineEdit(self)
        self.le_col1.setPlaceholderText('number')
        grid.addWidget(self.le_col1, 2, 1, 1, 1)

        self.lbl_col2 = QLabel('col2: ', self)
        grid.addWidget(self.lbl_col2, 2, 3, 1, 1)
        self.le_col2 = QLineEdit(self)
        self.le_col2.setPlaceholderText('number')
        grid.addWidget(self.le_col2, 2, 4, 1, 1)

        self.lbl_outfile = QLabel('output file: ', self)
        grid.addWidget(self.lbl_outfile, 3, 0, 1, 1)
        self.le_outfile = QLineEdit(self)
        self.le_outfile.setPlaceholderText('file name')
        grid.addWidget(self.le_outfile, 3, 1, 1, 3)

        self.btn_ok = QPushButton('OK', self)
        # self.btn_ok.setDisabled(True)
        self.btn_ok.clicked.connect(self.ok)
        grid.addWidget(self.btn_ok, 4, 2, 1, 1)

        self.setWindowTitle("csv convert")
        self.setLayout(grid)
        self.setContentsMargins(20, 20, 20, 20)
        self.setGeometry(300, 300, 400, 200)
        self.show()

    def ok(self):
        # importing csv module 
        filename = self.le_inputfile.text()
        fields = [] 
        rows = [] 

        col1 = int(self.le_col1.text())
        col2 = int(self.le_col2.text())
        row1 = int(self.le_row1.text())
        row2 = int(self.le_row2.text())

        # reading csv file 
        with open(filename, 'r') as csvfile: 
            # creating a csv reader object 
            csvreader = csv.reader(csvfile) 
            
            # extracting field names through first row 
            fields = next(csvreader) 
        
            # extracting each data row one by one 
            for index, row in enumerate(csvreader, start=1):
                if index >= row1 and index <= row2:
                    rows.append(row[col1-1:col2])
        
            # get total number of rows 
            print("Total no. of rows: %d"%(csvreader.line_num)) 
        
        # printing the field names 
        print('Field names are:' + ', '.join(field for field in fields)) 
        
        #  printing first 5 rows 
        print('\nFirst 5 rows are:\n')
        # print(rows) 
        writerow = []
        row_num = len(rows)
        if row_num != 0:
            col_num = len(rows[0])
        else:
            col_num = 0
        writefield = []

        gap = []
        for y in range(row_num):
            gap.append(y)
        writefield.append(gap)

        for x in range(col_num):
            new = []
            for y in range(row_num):
                new.append(rows[y][x])
            writerow.append(new)
        print(writerow)
        # name of csv file 
        filename = self.le_outfile.text() + ".xlsx"
        if os.path.exists(filename):

            df = pd.DataFrame(writerow, columns = writefield)
            #Load existing sheet as it is
            book = load_workbook(filename)
            #create a new sheet
            sheet = book.active
            # sheet = book.create_sheet("Sheet Name")

            #Load dataframe into new sheet
            for row in dataframe_to_rows(df, index=False, header=False):
                sheet.append(row)

            #Save the modified excel at desired location    
            book.save(filename)

            # df = pd.DataFrame(writerow, columns = writefield)
            # df.to_excel(filename, index=False, encoding='utf-8')
        else :
            df = pd.DataFrame(writerow, columns = writefield)
            df.to_excel(filename, index=False, header=False, encoding='utf-8')
        
    
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())

