import sys
import PySide6
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
import PySide6.QtGui.QDesktopServices

class MainWindow(QMainWindow): #creating a main window
    def __init__(self): #initializing class by calling the main class as self? may be
        super().__init__() #creating subclass

        self.setWindowTitle('BioSMA Bio-signal Multivariate Analysis')
        self.setGeometry(100, 100, 1600, 1700)
        self.setFont("Arial")
        button = QPushButton("File")
        button.setCheckable(True)
        button.clicked.connect(self.the_button_was_clicked)
# Set the central widget of the Window.
        self.setleftWidget(button)
        self.setGeometry(10,4,5,10)
    def the_button_was_clicked(self):
        print("File open")

class Qdesktopservices(QApplication):
       

#opening url
app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec() #calling the function to execute the app  
    
#step1: read no of channels and sampling rate in oops
#step2: remove dc offset - calculate mean avg and subtract each data point 
#step3: apply band passfilter
#step4: apply notch filter 
#step5: 

#module1 - fileopen and  sampling







