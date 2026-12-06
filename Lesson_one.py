from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QLineEdit,QPushButton,QVBoxLayout,QHBoxLayout
# app = QApplication([])
# win = QWidget()

#---M1--
# label=QLabel("Age: ",win)
# label.move(30,40)

# edit=QLineEdit(win)
# edit.move(110,40)

# lbl_natija=QLabel(win)
# lbl_natija.move(110,160)

# def ok():
#     age=edit.text()
#     edit.clear()
#     lbl_natija.setText(f"{2026-int(age)}-Tug'ilgan")
#     lbl_natija.adjustSize()

# btn=QPushButton("Ok",win)
# btn.move(110,90)
# btn.clicked.connect(ok)

# win.show()
# app.exec_()





#---M2---
# win.setStyleSheet("font-size:20px")
# label_name=QLabel("Name: ", win)
# label_name.move(30,30)

# label_phone=QLabel("Phone: ", win)
# label_phone.move(30,100)


# edit_name=QLineEdit(win)
# edit_name.move(110,30)

# edit_phone=QLineEdit(win)
# edit_phone.move(110,100)


# def clear():
#     edit_name.clear()
#     edit_phone.clear()

# btn_clear=QPushButton("Clear",win)
# btn_clear.move(15,170)
# btn_clear.clicked.connect(clear)

# label_natija=QLabel(win)
# label_natija.move(120,250)
# def ok():
#     name=edit_name.text()
#     phone=edit_phone.text()
#     label_natija.setText(f"{name} {phone}")
#     label_natija.adjustSize()
    

# btn_clear=QPushButton("Ok",win)
# btn_clear.move(170,170)
# btn_clear.clicked.connect(ok)

# win.show()
# app.exec_()




#---M3--
# class MYwindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.v_main_lay=QVBoxLayout()

#         self.btn_red=QPushButton("Red")
#         self.btn_red.clicked.connect(self.Red)

#         self.btn_Yellow=QPushButton("Yellow")
#         self.btn_Yellow.clicked.connect(self.Yellow)

#         self.btn_Green=QPushButton("Green")
#         self.btn_Green.clicked.connect(self.Green)

#         self.v_main_lay.addWidget(self.btn_red)
#         self.v_main_lay.addWidget(self.btn_Yellow)
#         self.v_main_lay.addWidget(self.btn_Green)

#         self.setLayout(self.v_main_lay)


#     def Red(self):
#      self.setStyleSheet("background: red")


#     def Yellow(self):
#        self.setStyleSheet("background: yellow")

#     def Green(self):
#        self.setStyleSheet("background: green")

# app=QApplication([])
# win=MYwindow()
# win.show()
# app.exec_()




#---M4---
# class Mywindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.v_main_lay=QVBoxLayout()

#         self.edit_name=QLineEdit()
#         self.edit_name.setPlaceholderText("Name")

#         self.edit_surname=QLineEdit()
#         self.edit_surname.setPlaceholderText("Surname")

#         self.edit_age=QLineEdit()
#         self.edit_age.setPlaceholderText("Age")

#         self.v_main_lay.addWidget(self.edit_name)
#         self.v_main_lay.addWidget(self.edit_surname)
#         self.v_main_lay.addWidget(self.edit_age)


#         self.setLayout(self.v_main_lay)


# app=QApplication([])
# win=Mywindow()
# win.show()
# app.exec_()




#---M5---
# class MYwindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.v_main_lay=QVBoxLayout()
#         self.edit_h_lay=QHBoxLayout()
#         self.btn_h_lay=QHBoxLayout()

#         self.edit_uzs=QLineEdit()
#         self.edit_uzs.setPlaceholderText("UZS...")

#         self.edit_usd=QLineEdit()
#         self.edit_usd.setPlaceholderText("USD..")

#         self.lbl=QLabel()

#         self.btn_clear=QPushButton("Clear")
#         self.btn_clear.clicked.connect(self.Clear)

#         self.btn_exit=QPushButton("Exit")
#         self.btn_exit.clicked.connect(exit)

#         self.btn_change=QPushButton("Change")
#         self.btn_change.clicked.connect(self.Change)
        

#         self.edit_h_lay.addWidget(self.edit_uzs)
#         self.edit_h_lay.addWidget(self.edit_usd)

#         self.btn_h_lay.addWidget(self.btn_clear)
#         self.btn_h_lay.addWidget(self.btn_change)
#         self.btn_h_lay.addWidget(self.btn_exit)

#         self.v_main_lay.addLayout(self.edit_h_lay)
#         self.v_main_lay.addWidget(self.lbl)
#         self.v_main_lay.addLayout(self.btn_h_lay)

        
#         self.setLayout(self.v_main_lay)

#     def Clear(self):
#         self.lbl.clear()
#         self.edit_uzs.clear()
#         self.edit_usd.clear()

#     def Change(self):
#         uzs=self.edit_uzs.text()
#         usd=self.edit_usd.text()
#         if uzs and usd or uzs=="" and usd=="":
#             self.lbl.setText("Bitta maydonni to'ldiring!")
#         elif usd:
#             self.lbl.setText(f"{round(float(usd)*12000,2)} so'm")
#         else:
#             self.lbl.setText(f"${round(float(uzs)/12000,2)}")






# app=QApplication([])
# win=MYwindow()
# win.show()

# app.exec_()





#---M6---
class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("font-size:20px")
        
        self.v_main_lay=QVBoxLayout()
        self.h_button=QHBoxLayout()

        self.lbl=QLabel("0")
        self.zikrs=QLabel("Subhanalloh")

        self.btn_Clear=QPushButton("Clear")
        self.btn_Clear.clicked.connect(self.Clear)

        self.btn_Change=QPushButton("Change")
        self.btn_Change.clicked.connect(self.Change)

        self.btn_Plus=QPushButton("Plus")
        self.btn_Plus.clicked.connect(self.Plus)

        self.btn_Foiz=QPushButton("Foiz")
        self.btn_Foiz.clicked.connect(self.Foiz)

        self.h_button.addWidget(self.btn_Clear)
        self.h_button.addWidget(self.btn_Change)
        self.h_button.addWidget(self.btn_Plus)
        self.h_button.addWidget(self.btn_Foiz)

        self.v_main_lay.addWidget(self.lbl)
        self.v_main_lay.addWidget(self.zikrs)
        self.v_main_lay.addLayout(self.h_button)
        self.setLayout(self.v_main_lay)

    def Clear(self):
        self.lbl.setText("0")


    def Change(self):
        zikrs = ["Subhanalloh", "Alhamdulillah", "Allohu Akbar", "Astaghfirulloh"]
        one=0
        temp=self.zikrs.text()
        for i in range(len(zikrs)):
            if temp==zikrs[i]:
                one=i
        if one == 3:
            temp=zikrs[0]
        else:
            temp=zikrs[one+1]

        self.zikrs.setText(temp)

    def Plus(self):
        temp=self.lbl.text()
        natija=int(temp)+1
        self.lbl.setText(f"{str(natija)}")
        self.adjustSize()


    def Foiz(self):
         
         soni=self.lbl.text()
         self.lbl.setText(f"{soni}-ta zikr qildingiz")
         self.adjustSize()


app=QApplication([])
win=MyWindow()
win.show()
app.exec_()

