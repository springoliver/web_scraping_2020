import tabula
from PyQt5.QtWidgets import *
import sys
import csv 
import pandas as pd
import os
import openpyxl
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows
try:
    from configparser import ConfigParser
except ImportError:
    from ConfigParser import ConfigParser  # ver. < 3.0
import glob
import wx

# init value
savepath = 'C:/savepath'
savefilename = '/report.pdf'
settingpath = './setting.ini'
ini_setting_section = 'setting'
ini_setting_pdfpath = 'pdfpath'
ini_setting_savepath = 'savepath'

class App(QWidget):

    def __init__(self):
        super().__init__()
        self.initSetting()
        self.initUI()

    def initSetting(self):
        # instantiate
        config = ConfigParser()
        # init setting
        if os.path.exists(settingpath) != True:
            config.add_section(ini_setting_section)
            config.set(ini_setting_section, ini_setting_pdfpath, '')
            config.set(ini_setting_section, ini_setting_savepath, savepath)
            with open(settingpath, 'w') as configfile:
                config.write(configfile)
        # parse existing file
        config.read(settingpath)
        self.m_sPdfpath = config.get(ini_setting_section, ini_setting_pdfpath)
        self.m_sSavepath = config.get(ini_setting_section, ini_setting_savepath)
        # if savepath is ""
        if self.m_sSavepath == '':
            self.m_sSavepath = 'C:/savepath'
        # save directory init
        if os.path.exists(self.m_sSavepath) != True:
            os.mkdir(self.m_sSavepath)
        
    def initUI(self):
        grid = QGridLayout()
        grid.setSpacing(10)

        self.lbl_inputpath = QLabel('Input path: ', self)
        grid.addWidget(self.lbl_inputpath, 0, 0, 1, 1)
        self.le_inputpath = QLineEdit(self)
        # self.le_inputfile.setPlaceholderText('file name(.pdf)')
        self.le_inputpath.setText(self.m_sPdfpath)
        grid.addWidget(self.le_inputpath, 0, 1, 1, 4)
        # multi input path
        self.m_btnPdf = QPushButton('...', self)
        self.m_btnPdf.clicked.connect(self.setPdfPath)
        grid.addWidget(self.m_btnPdf, 0, 5, 1, 1)

        self.lbl_outpath = QLabel('Output path: ', self)
        grid.addWidget(self.lbl_outpath, 3, 0, 1, 1)
        self.le_outpath = QLineEdit(self)
        # self.le_outpath.setPlaceholderText('file name')
        self.le_outpath.setText(self.m_sSavepath)
        grid.addWidget(self.le_outpath, 3, 1, 1, 4)
        # save path
        self.m_btnSave = QPushButton('...', self)
        self.m_btnSave.clicked.connect(self.setSavePath)
        grid.addWidget(self.m_btnSave, 3, 5, 1, 1)

        self.btn_ok = QPushButton('Start', self)
        self.btn_ok.clicked.connect(self.ok)
        grid.addWidget(self.btn_ok, 4, 2, 1, 1)

        self.setWindowTitle("csv convert")
        self.setLayout(grid)
        self.setContentsMargins(20, 20, 20, 20)
        self.setGeometry(300, 300, 400, 200)
        self.show()

    def ok(self):
        # tabula.environment_info()
        path = self.m_sPdfpath
        for filename in glob.glob(os.path.join(path, '*.pdf')):
            with open(os.path.join(os.getcwd(), filename), 'r') as f:
                self.convert(filename)
                print(filename)
        print("done")

    def convert(self, filename):
        # filename = self.le_inputpath.text()
        tabula.convert_into(filename, "tmp.csv", pages=1)
        filename = "tmp.csv"
        rows = [] 
        
        col1 = 1
        col2 = 2
        row1 = 1
        row2 = 4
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
        for y in range(row_num):
            gap.append('col')
        writefield.append(gap)
        # print(writefield)

        for x in range(col_num):
            if x == 1:
                new = []
                for y in range(row_num + 1):
                    if y < row_num:
                        if y == 0:
                            new.append(rows[y][x])
                        if y == 1:
                            row_tmp = rows[3][x].split(' ')
                            if row_tmp[0] == 'Destino':
                                new.append(rows[y+1][x])
                            else :
                                new.append(rows[y+1][x] + ' ' + rows[3][x])
                        elif y == 2:
                            new.append(rows[y-1][x])
                    if y == row_num:
                        new.append(tmp[0][x])
                writerow.append(new)
        filename = self.le_outpath.text() + "/result.xlsx"
        # if this is non-editable pdf, occur error message
        if writerow == []:
            app = wx.App()
            title = 'Error de archivo PDF'
            message = filename + 'es un archivo no editable.\nCámbielo con un archivo editable y ejecútelo.'
            msg_dlg = wx.MessageDialog(None, message, title, wx.OK | wx.ICON_ERROR)
            val = msg_dlg.ShowModal()
            msg_dlg.Show()
            msg_dlg.Destroy() 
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

    def setPdfPath(self):
        dir_path = QFileDialog.getExistingDirectory(
            self,
            "Open a folder",
            self.m_sPdfpath,
            QFileDialog.ShowDirsOnly
        )
        self.le_inputpath.setText(dir_path)
        self.m_sPdfpath = dir_path

        config = ConfigParser()
        config.read(settingpath)
        config.set(ini_setting_section, ini_setting_pdfpath, dir_path)
        with open(settingpath, 'w') as configfile:
            config.write(configfile)

    def setSavePath(self):
        dir_path = QFileDialog.getExistingDirectory(
            self,
            "Open a folder",
            self.m_sSavepath,
            QFileDialog.ShowDirsOnly
        )
        self.le_outpath.setText(dir_path)
        self.m_sSavepath = dir_path
        
        config = ConfigParser()
        config.read(settingpath)
        config.set(ini_setting_section, ini_setting_savepath, dir_path)
        with open(settingpath, 'w') as configfile:
            config.write(configfile)
    
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())

