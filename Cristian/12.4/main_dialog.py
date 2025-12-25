from PyQt5.QtWidgets import *
from PyQt5 import QtCore, QtGui
import _thread
import sys
import os
import datetime
try:
    from configparser import ConfigParser
except ImportError:
    from ConfigParser import ConfigParser  # ver. < 3.0


# init value
savepath = 'D:/savepath'
savefilename = '/report.pdf'
settingpath = './setting.ini'
ini_setting_section = 'setting'
ini_setting_excelpath = 'excelpath'
ini_setting_imagepath = 'imagepath'
ini_setting_savepath = 'savepath'

graphic_excel_name = '/60K Fluid Level Reports  03-08-2020.xlsx'
date = datetime.datetime(2020, 8, 3)

class MainDlg(QWidget):
    def __init__(self):
        super().__init__()
        self.initSetting()
        self.initUI()
        self.graphic = None
    def initSetting(self):
        # instantiate
        config = ConfigParser()
        # init setting
        if os.path.exists(settingpath) != True:
            config.add_section(ini_setting_section)
            config.set(ini_setting_section, ini_setting_excelpath, '')
            config.set(ini_setting_section, ini_setting_imagepath, '')
            config.set(ini_setting_section, ini_setting_savepath, savepath)
            with open(settingpath, 'w') as configfile:
                config.write(configfile)
        # parse existing file
        config.read(settingpath)
        self.m_sExcelpath = config.get(ini_setting_section, ini_setting_excelpath)
        self.m_sImagepath = config.get(ini_setting_section, ini_setting_imagepath)
        self.m_sSavepath = config.get(ini_setting_section, ini_setting_savepath)
        # save directory init
        if os.path.exists(self.m_sSavepath) != True:
            os.mkdir(self.m_sSavepath)
    def initUI(self):
        grid = QGridLayout()
        grid.setSpacing(10)
        ### excel path ########
        lb_excelpath = QLabel('Excel path:', self)
        lb_excelpath.setStyleSheet("QLabel { color : green;}")
        grid.addWidget(lb_excelpath, 0, 0, 1, 1)
        
        self.m_leExcelpath = QLineEdit(self)
        self.m_leExcelpath.setText(self.m_sExcelpath)
        # self.m_leExcelpath.setPlaceholderText('Word1Url, Word2Url')
        grid.addWidget(self.m_leExcelpath, 0, 1, 1, 4)

        self.m_btnExcel = QPushButton('...', self)
        self.m_btnExcel.clicked.connect(self.setExcelPath)
        grid.addWidget(self.m_btnExcel, 0, 5, 1, 1)
        ### image path ##########
        lbl_imagepath = QLabel('Image path:', self)
        lbl_imagepath.setStyleSheet("QLabel { color : green;}")
        grid.addWidget(lbl_imagepath, 1, 0, 1, 1)
        
        self.m_leImagepath = QLineEdit(self)
        self.m_leImagepath.setText(self.m_sImagepath)
        # self.m_leImagepath.setPlaceholderText('Word1Url, Word2Url')
        grid.addWidget(self.m_leImagepath, 1, 1, 1, 4)

        self.m_btnImage = QPushButton('...', self)
        self.m_btnImage.clicked.connect(self.setImagePath)
        grid.addWidget(self.m_btnImage, 1, 5, 1, 1)
        ### save path ############
        lbl_savepath = QLabel('save path:', self)
        lbl_savepath.setStyleSheet("QLabel { color : green;}")
        grid.addWidget(lbl_savepath, 2, 0, 1, 1)
        
        self.m_leSavepath = QLineEdit(self)
        self.m_leSavepath.setText(self.m_sSavepath)
        # self.m_leSavepath.setPlaceholderText('Word1Url, Word2Url')
        grid.addWidget(self.m_leSavepath, 2, 1, 1, 4)

        self.m_btnSave = QPushButton('...', self)
        self.m_btnSave.clicked.connect(self.setSavePath)
        grid.addWidget(self.m_btnSave, 2, 5, 1, 1)

        self.m_btnStart = QPushButton('Start', self)
        self.m_btnStart.clicked.connect(self.start)
        grid.addWidget(self.m_btnStart, 3, 5, 1, 1)

        self.setLayout(grid)
        self.setContentsMargins(20, 20, 20, 20)
        self.setGeometry(300, 300, 350, 260)
        self.setWindowTitle('Report PDF Window')
        self.show()
    def setExcelPath(self):
        dir_path = QFileDialog.getExistingDirectory(
            self,
            "Open a folder",
            self.m_sExcelpath,
            QFileDialog.ShowDirsOnly
        )
        self.m_leExcelpath.setText(dir_path)
        self.m_sExcelpath = dir_path

        config = ConfigParser()
        config.read(settingpath)
        config.set(ini_setting_section, ini_setting_excelpath, dir_path)
        with open(settingpath, 'w') as configfile:
            config.write(configfile)
    def setImagePath(self):
        dir_path = QFileDialog.getExistingDirectory(
            self,
            "Open a folder",
            self.m_sImagepath,
            QFileDialog.ShowDirsOnly
        )
        self.m_leImagepath.setText(dir_path)
        self.m_sImagepath = dir_path
        
        config = ConfigParser()
        config.read(settingpath)
        config.set(ini_setting_section, ini_setting_imagepath, dir_path)
        with open(settingpath, 'w') as configfile:
            config.write(configfile)
    def setSavePath(self):
        dir_path = QFileDialog.getExistingDirectory(
            self,
            "Open a folder",
            self.m_sSavepath,
            QFileDialog.ShowDirsOnly
        )
        self.m_leSavepath.setText(dir_path)
        self.m_sSavepath = dir_path
        
        config = ConfigParser()
        config.read(settingpath)
        config.set(ini_setting_section, ini_setting_savepath, dir_path)
        with open(settingpath, 'w') as configfile:
            config.write(configfile)
    def start(self):
        if self.m_sExcelpath == '':
            return
        if self.m_sImagepath == '':
            return
        if os.path.exists(self.m_sSavepath) != True:
            return
        
        ### graphic ###########
        
        
if __name__ == '__main__':
    app = QApplication(sys.argv)
    mainDlg = MainDlg()
    mainDlg.show()
    app.exec_()

    