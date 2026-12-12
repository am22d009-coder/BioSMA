
        


#drag drop files 
# class dragdrop_files(QMimeData):
#             f_importfile = file_menu.addAction("Import File")
#             f_importfile.triggered.connect(self.open_file)
# fileimport = dragdrop_files()
# fileimport.show()



def open_file(self):
         openfile = QFileDialog.getOpenFileName(self, "Open CSV File", "", "CSV Files (*.csv);;All Files (*)")
         
       
def dragEnterEvent(self):
        file_enterevnt = QMimeData.urls(self)
        # if f_importfile.mimeData().hasUrls():
        #      f_importfile.acceptProposedAction()
             
def dropEvent(self, f_importfile):
                  if f_importfile.mimeData().hasUrls():
                #    for url in f_importfile.mimeData().urls():
                             








