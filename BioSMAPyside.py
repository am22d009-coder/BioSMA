import sys
from PySide6.QtCore import QSize, Qt, QUrl, QMimeData
from PySide6.QtGui import QAction, QIcon, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QLabel,
    QMainWindow,
    QStatusBar,
    QToolBar, QFileDialog, QTableWidget     
)


#methods - is a type of function defined inside a class - belongs to specific object, taking 'self' as their first parameter. 
#creating a class mainwindow of the application
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        #main-window 
        self.setWindowTitle("BioSMA Bio-signal Multivariate Analysis")
              

        self.setStatusBar(QStatusBar(self))
        self.settable = QTableWidget() #creating qtable widget
        self.setCentralWidget(self.settable)

        
        #menu bar yayyyyy
        mb = self.menuBar()

        #FILE
        file_menu = mb.addMenu("&File")
        
        #IMPORT FILE
        #Qmime data acts as a container to hold the data - while dragging and dropping the file into container - acts as middle envelope 
        #label the type of data - file type eg. image, text or file url, QAPP checks the compatibility of the data accessing through QMime, if its compatible then it unpacks the data. 

        f_importfile = file_menu.addAction( "Import File")
        # file_enterevent = QMimeData.urls(self.dragEnterEvent)
    
        f_importfile.triggered.connect(self.open_file)
        # f_importfile.triggered.connect(self.dragEnterEvent)
        # f_importfile.triggered.connect(self.dropEvent)
        
        # setUrls(), urls(), hasUrls()
        # qmimedata

    



        f_exptfile = file_menu.addAction("Export file")
        
        

        f_submenu3 = file_menu.addAction("Open")
        

        f_submenu4 = file_menu.addAction("Save Analysis")
        

        f_submenu5 = file_menu.addAction("Save Analysis as")
        





        #EDIT

        edit_menu = mb.addMenu("&Edit")
        e_submenu1 = edit_menu.addAction("Cut")
        e_submenu2 = edit_menu.addAction("Copy")
        e_submenu3 = edit_menu.addAction("Paste")
        e_submenu4 = edit_menu.addAction("Insert")
        e_submenu5 = edit_menu.addAction("Delete")




        #PLOT
        plot_menu = mb.addMenu("&Plot")






        signal_processing = mb.addMenu("&Signal processing")
        
        dc_offset = signal_processing.addAction("DC Offset removal")
        butter_low = signal_processing.addAction("Butterworth lowpass filter")

        butter_high = signal_processing.addAction("Butterworth Highpass filter")
        butter_band = signal_processing.addAction("Butterworth Bandpass filter")
        notch = signal_processing.addAction("Notch Filter")
        wavelet = signal_processing.addAction("Wavelet Coherence")
        




        feature_extraction = mb.addMenu("&Feature extraction")
        segmentation = feature_extraction.addAction("Power Spectral Density")
        segmentation1 = feature_extraction.addAction("Root Mean Square")
        # psd_method = segmentation.associatedObjects("Welches Method")




        statistics_menu = mb.addMenu("&Statistics")





        # edit_action = edit_menu.addAction("&cut")



        # open_browser = file_menu.addAction(filebtn)
        # # open_browser.triggered.getOpenFileNames(getopenfile)
        # file_menu.addSeparator()

    def open_file(self):
         openfile = QFileDialog.getOpenFileName(self, "Open CSV File", "", "CSV Files (*.csv);;All Files (*)")
         
       
    # def dragEnterEvent(self):
    #     file_enterevnt = QMimeData.urls(self)
    #     # if f_importfile.mimeData().hasUrls():
    #     #      f_importfile.acceptProposedAction()
             
    # def dropEvent(self, f_importfile):
    #             #   if f_importfile.mimeData().hasUrls():
    #             #    for url in f_importfile.mimeData().urls():
                                      

         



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















