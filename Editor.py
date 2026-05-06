from PyQt5.QtWidgets import  QWidget, QPushButton,QLabel,QApplication,QVBoxLayout,QHBoxLayout,QListWidget
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle("Photo editor")

button = QPushButton("Folder")
button2 = QPushButton("Left")
button3 = QPushButton("Right")
button4 = QPushButton("Sharpness")
button5 = QPushButton("Mirror")
button6 = QPushButton("B&W")
img=QLabel()
vbox=QVBoxLayout()
vbox.addWidget(button)
lista=QListWidget()
vbox.addWidget(lista)

hbox=QHBoxLayout()
hbox.addWidget(button2)
hbox.addWidget(button3)
hbox.addWidget(button4)
hbox.addWidget(button5)
hbox.addWidget(button6)

vbox2=QVBoxLayout()
vbox2.addWidget(img)

vbox3=QVBoxLayout()
vbox3.addLayout(vbox2)
vbox3.addLayout(hbox)

ybox=QHBoxLayout()
ybox.addLayout(vbox)
ybox.addLayout(vbox3)

main_win.setLayout(ybox)
main_win.show()
app.exec_()

