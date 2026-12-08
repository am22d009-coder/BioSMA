import sys
from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtGui import QAction, QIcon, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QLabel,
    QMainWindow,
    QStatusBar,
    QToolBar, QFileDialog     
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
        tb.setIconSize(QSize(16, 16))
        self.addToolBar(tb)
              
        filebtn = QAction(QIcon("istockphoto-2177279919-612x612.jpg"),"Import Files", self)
        filebtn.setStatusTip("file btn clicked")
        filebtn.triggered.connect(self.toolb_clicked)
        filebtn.setCheckable(False)
        tb.addAction(filebtn)
        

        self.setStatusBar(QStatusBar(self))
        #menu bar yayyyyy
        mb = self.menuBar()
        file_menu = mb.addMenu("&File")
        file_menu.addAction(filebtn)
        file_menu.addSeparator()
        f_submenu = file_menu.addMenu("Import File")
        f_submenu.addAction(filebtn)

    def toolb_clicked(self, s):
            print("click", s)

    class QFileDialog():
         def __init__(self):
              dialog = QFileDialog(self)
              dialog.setNameFilter(tr(Text files(.*csv)))



         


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















