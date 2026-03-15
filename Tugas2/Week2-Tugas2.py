# Nama  : Wadis Freandly
# NIM   : F1D02310094
# Kelas : D-2023

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QMessageBox
)
from PySide6.QtCore import Qt


class KonversiSuhu(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Konversi Suhu")
        self.setFixedWidth(420)
        self.center_on_screen()

        self.setStyleSheet("""
        QWidget{
            background:#f2f2f2;
            font-family:Segoe UI;
        }

        QLabel#label_instruksi{
            color:#333;
            font-size:12px;
        }

        QLineEdit{
            border:2px solid #4CAF50;
            border-radius:6px;
            padding:8px;
            background:#eaf7ea;
            font-size:12px;
            color:black;
        }

        QPushButton{
            background:#3f8ec4;
            color:white;
            border-radius:6px;
            padding:10px;
            font-weight:bold;
            font-size:12px;
        }

        QPushButton:hover{
            background:#2f7bb3;
        }
        """)

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20,20,20,20)

        title = QLabel("KONVERSI SUHU")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
        background:#3f8ec4;
        color:white;
        padding:12px;
        border-radius:6px;
        font-weight:bold;
        font-size:14px;
        """)
        main_layout.addWidget(title)

        label_input = QLabel("Masukkan Suhu (Celsius):")
        label_input.setObjectName("label_instruksi")
        main_layout.addWidget(label_input)

        self.input_suhu = QLineEdit()
        self.input_suhu.setPlaceholderText("Contoh: 100")
        main_layout.addWidget(self.input_suhu)

        button_layout = QHBoxLayout()

        self.btn_f = QPushButton("Fahrenheit")
        self.btn_k = QPushButton("Kelvin")
        self.btn_r = QPushButton("Reamur")

        button_layout.addWidget(self.btn_f)
        button_layout.addWidget(self.btn_k)
        button_layout.addWidget(self.btn_r)

        main_layout.addLayout(button_layout)

        self.result_box = QLabel("")
        self.result_box.setWordWrap(True)
        self.result_box.setMinimumHeight(90)
        self.result_box.setAlignment(Qt.AlignLeft)

        self.result_box.setStyleSheet("""
        QLabel{
            background:#a9bfd6;
            border-left:5px solid #0f3f73;
            border-radius:6px;
            padding:15px;
            color:#0f3f73;
            font-size:13px;
        }
        """)

        main_layout.addWidget(self.result_box)

        self.btn_f.clicked.connect(lambda: self.hitung_konversi("F"))
        self.btn_k.clicked.connect(lambda: self.hitung_konversi("K"))
        self.btn_r.clicked.connect(lambda: self.hitung_konversi("R"))

        self.setLayout(main_layout)

    def hitung_konversi(self, unit):

        try:
            celsius = float(self.input_suhu.text().replace(',', '.'))

            if unit == "F":
                hasil = (celsius * 9/5) + 32
                teks = f"<b>Hasil Konversi:</b><br><br>{celsius} Celsius = {hasil:.2f} Fahrenheit"

            elif unit == "K":
                hasil = celsius + 273.15
                teks = f"<b>Hasil Konversi:</b><br><br>{celsius} Celsius = {hasil:.2f} Kelvin"

            elif unit == "R":
                hasil = celsius * 4/5
                teks = f"<b>Hasil Konversi:</b><br><br>{celsius} Celsius = {hasil:.2f} Reamur"

            self.result_box.setText(teks)

        except ValueError:
            QMessageBox.warning(self,"Error Input","Masukkan angka yang valid!")

    def center_on_screen(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x,y)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KonversiSuhu()
    window.show()
    sys.exit(app.exec())