from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QLineEdit,QHBoxLayout,QVBoxLayout


class Kalkulyator(QWidget):
    def __init__(self):
        super().__init__()

        self.v_main_lay=QVBoxLayout()
        self.h_one_num=QHBoxLayout()
        self.h_two_num=QHBoxLayout()
        self.h_three_num=QHBoxLayout()
        self.h_four_num=QHBoxLayout()
        self.h_five_num=QHBoxLayout()




        self.lbl=QLabel()

        self.Clear=QPushButton("C")
        self.Clear.clicked.connect(self.Tozala)
        self.foiz=QPushButton("%")
        self.foiz.clicked.connect(self.foizz)
        self.one_clear=QPushButton("C_ONE")
        self.one_clear.clicked.connect(self.bitta_tozala)
        self.Boluv=QPushButton("/") 
        self.Boluv.clicked.connect(self.Bolish)


        self.seven=QPushButton("7")
        self.seven.clicked.connect(self.yetti)
        self.eight=QPushButton("8")
        self.eight.clicked.connect(self.sakkiz)
        self.nine=QPushButton("9")
        self.nine.clicked.connect(self.toqqiz)
        self.kopaytiruv=QPushButton("*")
        self.kopaytiruv.clicked.connect(self.kopaytirish)


        self.four=QPushButton("4")
        self.four.clicked.connect(self.tort)
        self.five=QPushButton("5")
        self.five.clicked.connect(self.besh)
        self.six=QPushButton("6")
        self.six.clicked.connect(self.olti)
        self.minus=QPushButton("-")
        self.minus.clicked.connect(self.ayiruv)



        self.one=QPushButton("1")
        self.one.clicked.connect(self.bir)
        self.two=QPushButton("2")
        self.two.clicked.connect(self.ekki)
        self.three=QPushButton("3")
        self.three.clicked.connect(self.uch)
        self.plus=QPushButton("+")
        self.plus.clicked.connect(self.qoshuv)



        self.nmadur=QPushButton("x²")
        self.nmadur.clicked.connect(self.kvadratga)
        self.zero=QPushButton("0")
        self.zero.clicked.connect(self.nol)
        self.nuqta=QPushButton(".")
        self.nuqta.clicked.connect(self.nuqtalash)
        self.barobar=QPushButton("=")
        self.barobar.clicked.connect(self.natija)



        self.h_one_num.addWidget(self.Clear)
        self.h_one_num.addWidget(self.foiz)
        self.h_one_num.addWidget(self.one_clear)
        self.h_one_num.addWidget(self.Boluv)


        self.h_two_num.addWidget(self.seven)
        self.h_two_num.addWidget(self.eight)
        self.h_two_num.addWidget(self.nine)
        self.h_two_num.addWidget(self.kopaytiruv)



        self.h_three_num.addWidget(self.four)
        self.h_three_num.addWidget(self.five)
        self.h_three_num.addWidget(self.six)
        self.h_three_num.addWidget(self.minus)


        self.h_four_num.addWidget(self.one)
        self.h_four_num.addWidget(self.two)
        self.h_four_num.addWidget(self.three)
        self.h_four_num.addWidget(self.plus)


        self.h_five_num.addWidget(self.nmadur)
        self.h_five_num.addWidget(self.zero)
        self.h_five_num.addWidget(self.nuqta)
        self.h_five_num.addWidget(self.barobar)


        self.v_main_lay.addWidget(self.lbl)
        self.v_main_lay.addLayout(self.h_one_num)
        self.v_main_lay.addLayout(self.h_two_num)
        self.v_main_lay.addLayout(self.h_three_num)
        self.v_main_lay.addLayout(self.h_four_num)
        self.v_main_lay.addLayout(self.h_five_num)

        self.setLayout(self.v_main_lay)








#---Labelda korinishi uchun---
    def Tozala(self):
        self.lbl.setText("")

    def bitta_tozala(self):
        self.lbl.setText(self.lbl.text()[:-1])

    def foizz(self):
        self.lbl.setText(self.lbl.text() + "%")

    def Bolish(self):
        self.lbl.setText(self.lbl.text() + "/")


    


    def nol(self):
        self.lbl.setText(self.lbl.text() + "0")

    def kvadratga(self):
        son=float(self.lbl.text())
        self.lbl.setText(str(son*son))
    def nuqtalash(self):
        self.lbl.setText(self.lbl.text() + ".")

    def natija(self):
        matn=self.lbl.text()
        matn=matn.replace("%","/100")
        javob=eval(matn)
        self.lbl.setText(str(javob))


    def bir(self):
        self.lbl.setText(self.lbl.text() + "1")

    def ekki(self):
        self.lbl.setText(self.lbl.text() + "2")

    def uch(self):
        self.lbl.setText(self.lbl.text() + "3")

    def qoshuv(self):
        self.lbl.setText(self.lbl.text() + "+")

    def tort(self):
        self.lbl.setText(self.lbl.text() + "4")

    def besh(self):
        self.lbl.setText(self.lbl.text() + "5")

    def olti(self):
        self.lbl.setText(self.lbl.text() + "6")

    def ayiruv(self):
        self.lbl.setText(self.lbl.text() + "-")

    def yetti(self):
        self.lbl.setText(self.lbl.text() + "7")

    def sakkiz(self):
        self.lbl.setText(self.lbl.text() + "8")

    def toqqiz(self):
        self.lbl.setText(self.lbl.text() + "9")

    def kopaytirish(self):
        self.lbl.setText(self.lbl.text() + "*")


    
app=QApplication([])
win=Kalkulyator()
win.show()
app.exec_()
