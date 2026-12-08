import sys
from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtGui import QAction, QIcon, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QLabel,
    QMainWindow,
    QStatusBar,
    QToolBar, 
)

#creating a class mainwindow of the application
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BioSMA Bio-signal Multivariate Analysis")
        label = QLabel("File") #Adding label
        label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.setCentralWidget(label)
        tb = QToolBar("File- main tool bar")#creating toolbar
        self.addToolBar(tb)
        button = QCheckBox(tb)
        



        
        filebtn = QAction("File",self)
        filebtn.setStatusTip("")



# #qicon 
# def icon()
#     self.Qvboxlayout(QIcon())
# #adding actions to tool bar
# D:\
# #adding statusbar

# #opening browser - define a function 
# def openfile():

# QDesktopservices.QUrl()

#creating an app variable
biosma = QApplication([])
mwindow = MainWindow()
mwindow.show
biosma.exec()





    
#step1: read no of channels and sampling rate in oops
#step2: remove dc offset - calculate mean avg and subtract each data point 
#step3: apply band passfilter
#step4: apply notch filter 
#step5: 

#module1 - fileopen and  sampling







