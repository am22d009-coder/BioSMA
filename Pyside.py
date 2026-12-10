import sys
from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtGui import QAction, QIcon, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QLabel,
    QMainWindow,
    QStatusBar,
    QToolBar, QFileDialog,      
)


#methods - is a type of function defined inside a class - belongs to specific object, taking 'self' as their first parameter. 
#creating a class mainwindow of the application
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        #main-window 
        self.setWindowTitle("BioSMA Bio-signal Multivariate Analysis")


        #creating tool bar       
        tb = QToolBar("File - main tool bar")
        tb.setIconSize(QSize(16, 16))
        self.addToolBar(tb)

        # #Adding icon to the toolbar      
        filebtn = QAction(QIcon("istockphoto-2177279919-612x612.jpg"),"Import Files", self)
        filebtn.setStatusTip("file btn clicked")
        filebtn.triggered.connect(self.toolb_clicked)
        filebtn.setCheckable(False)
        tb.addAction(filebtn)
            

        self.setStatusBar(QStatusBar(self))

        


        #menu bar yayyyyy
        mb = self.menuBar()
        #FILE
        file_menu = mb.addMenu("&File")
        f_submenu = file_menu.addMenu("Import File")
        # openfile = QFileDialog.getOpenFileName(self, "csv files (*.csv)")
        f_submenu.addAction(filebtn)
        # file_menu.clicked.connect(self.openfile)



        f_submenu2 = file_menu.addMenu("Export file")
        f_submenu2.addAction(filebtn)

        f_submenu3 = file_menu.addMenu("Open")
        f_submenu3.addAction(filebtn)

        f_submenu4 = file_menu.addMenu("Save Analysis")
        f_submenu4.addAction(filebtn)

        f_submenu5 = file_menu.addMenu("Save Analysis as")
        f_submenu5.addAction(filebtn)





        #EDIT

        edit_menu = mb.addMenu("&Edit")




        plot_menu = mb.addMenu("&Plot")





        signal_processing = mb.addMenu("&Signal processing")


        feature_extraction = mb.addMenu("&Feature extraction")




        statistics_menu = mb.addMenu("&Statistics")





        # edit_action = edit_menu.addAction("&cut")



        open_browser = file_menu.addAction(filebtn)
        # open_browser.triggered.getOpenFileNames(getopenfile)
        file_menu.addSeparator()

    # def getopenfile(self):

             

        

   


    def toolb_clicked(self, s):
            print("click", s)

        #creating button-pc interaction to import the files

    # class FileDialog(QFileDialog):
    #      def __init__(self):
    #           dialog = QFileDialog(self)

    #           fileName = QFileDialog.getOpenFileName(self, ("Open Image"), "/home/jana", tr("Image Files (*.png *.jpg *.bmp)"))
    #           dialog.setNameFilter(fileName(.*csv))
    #            #should create using static function
#what is tr and why it is not defined?
#tr is a built in

         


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















