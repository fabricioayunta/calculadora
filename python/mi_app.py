import sys
from PyQt6.QtWidgets import QApplication, QDialog
from interfaz import Ui_Dialog


class MiVentana(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.expresion = ""

        # 🔢 NÚMEROS
        self.ui.pushButton.clicked.connect(lambda: self.agregar("7"))
        self.ui.pushButton_2.clicked.connect(lambda: self.agregar("8"))
        self.ui.pushButton_3.clicked.connect(lambda: self.agregar("9"))
        self.ui.pushButton_5.clicked.connect(lambda: self.agregar("4"))
        self.ui.pushButton_6.clicked.connect(lambda: self.agregar("5"))
        self.ui.pushButton_4.clicked.connect(lambda: self.agregar("6"))
        self.ui.pushButton_8.clicked.connect(lambda: self.agregar("1"))
        self.ui.pushButton_9.clicked.connect(lambda: self.agregar("2"))
        self.ui.pushButton_7.clicked.connect(lambda: self.agregar("3"))
        self.ui.pushButton_11.clicked.connect(lambda: self.agregar("0"))

        # ➕ OPERADORES
        self.ui.pushButton_15.clicked.connect(lambda: self.agregar("+"))
        self.ui.pushButton_14.clicked.connect(lambda: self.agregar("-"))
        self.ui.pushButton_13.clicked.connect(lambda: self.agregar("*"))
        self.ui.pushButton_19.clicked.connect(lambda: self.agregar("/"))

        # 🔘 DECIMAL
        self.ui.pushButton_12.clicked.connect(lambda: self.agregar("."))

        # 🟰 IGUAL
        self.ui.pushButton_16.clicked.connect(self.calcular)

        # 🧹 LIMPIAR TODO (C)
        self.ui.pushButton_20.clicked.connect(self.limpiar)

        # 🧽 CLEAR ENTRY (CE)
        self.ui.pushButton_18.clicked.connect(self.limpiar)

        # 🔙 BORRAR UNO (<)
        self.ui.pushButton_17.clicked.connect(self.borrar)

        # ➕➖ CAMBIAR SIGNO
        self.ui.pushButton_10.clicked.connect(self.cambiar_signo)

    # ---------------- FUNCIONES ---------------- #

    def agregar(self, texto):
        self.expresion += texto
        self.ui.label.setText(self.expresion)

    def calcular(self):
        try:
            resultado = str(eval(self.expresion))
            self.ui.label.setText(resultado)
            self.expresion = resultado
        except:
            self.ui.label.setText("Error")
            self.expresion = ""

    def limpiar(self):
        self.expresion = ""
        self.ui.label.setText("0")

    def borrar(self):
        self.expresion = self.expresion[:-1]
        self.ui.label.setText(self.expresion if self.expresion else "0")

    def cambiar_signo(self):
        try:
            if self.expresion:
                if self.expresion.startswith("-"):
                    self.expresion = self.expresion[1:]
                else:
                    self.expresion = "-" + self.expresion
                self.ui.label.setText(self.expresion)
        except:
            self.ui.label.setText("Error")
            self.expresion = ""


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = MiVentana()
    ventana.show()
    sys.exit(app.exec())