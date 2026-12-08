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
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setCentralWidget(label)
        
        tb = QToolBar("File - main tool bar")#creating toolbar
        self.addToolBar(tb)
              
        filebtn = QAction("click File", self)
        filebtn.setStatusTip("file btn clicked")
        filebtn.triggered.connect(self.toolb_clicked)
        tb.addAction(filebtn)

def toolb_clicked(self, s):
    print("click", s)
app = QApplication([])
window = MainWindow()
window.show()
app.exec()

# #creating an app variable
# biosma = QApplication([])
# mwindow = MainWindow()
# mwindow.show
# biosma.exec()

# #qicon 
# def icon()
#     self.Qvboxlayout(QIcon())
# #adding actions to tool bar
# D:\
# #adding statusbar

# #opening browser - define a function 
# def openfile():

# QDesktopservices.QUrl()















