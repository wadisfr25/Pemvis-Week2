# Nama  : Wadis Freandly
# NIM   : F1D02310094
# Kelas : D-2023

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QComboBox, QMessageBox, QFrame
)

class FormBiodata(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setFixedWidth(360)

        # INPUT
        self.input_nama = QLineEdit()
        self.input_nama.setPlaceholderText("Masukkan Nama Lengkap")

        self.input_nim = QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM")

        self.input_kelas = QLineEdit()
        self.input_kelas.setPlaceholderText("Contoh: TI-2A")

        self.combo_gender = QComboBox()
        self.combo_gender.addItems(["Laki-laki", "Perempuan"])

        # BUTTON
        self.btn_tampil = QPushButton("Tampilkan")
        self.btn_reset = QPushButton("Reset")

        self.btn_tampil.setObjectName("btnTampil")
        self.btn_reset.setObjectName("btnReset")

        # LABEL HASIL
        self.label_hasil = QLabel("")
        self.label_hasil.setWordWrap(True)
        self.label_hasil = QLabel("")
        self.label_hasil.setWordWrap(True)
        self.label_hasil.setStyleSheet("background: transparent;")

        # FRAME HASIL
        hasil_frame = QFrame()
        hasil_frame.setObjectName("hasilFrame")

        hasil_layout = QVBoxLayout()
        hasil_layout.addWidget(self.label_hasil)
        hasil_frame.setLayout(hasil_layout)

        # FORM
        form_layout = QVBoxLayout()

        form_layout.addWidget(QLabel("Nama Lengkap:"))
        form_layout.addWidget(self.input_nama)

        form_layout.addWidget(QLabel("NIM:"))
        form_layout.addWidget(self.input_nim)

        form_layout.addWidget(QLabel("Kelas:"))
        form_layout.addWidget(self.input_kelas)

        form_layout.addWidget(QLabel("Jenis Kelamin:"))
        form_layout.addWidget(self.combo_gender)

        # BUTTON
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_tampil)
        button_layout.addWidget(self.btn_reset)

        # MAIN LAYOUT
        main_layout = QVBoxLayout()
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(20,20,20,20)

        main_layout.addLayout(form_layout)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(hasil_frame)

        self.setLayout(main_layout)

        # EVENT
        self.btn_tampil.clicked.connect(self.tampilkan_data)
        self.btn_reset.clicked.connect(self.reset_form)

        # STYLE
        self.setStyleSheet("""
        QWidget{
            background:#f2f2f2;
            font-family:Segoe UI;
            font-size:13px;
            color:#333;
        }

        QLineEdit{
            border:2px solid #28a745;
            border-radius:6px;
            padding:7px;
            background:#eaf7ea;
        }

        QComboBox{
            border:1px solid #d0d0d0;
            border-radius:6px;
            padding:7px;
            background:#f5f5f5;
        }

        QPushButton{
            padding:8px;
            border-radius:6px;
            font-weight:bold;
        }

        #btnTampil{
            background:#3f8ec4;
            color:white;
        }

        #btnReset{
            background:#8a9a9b;
            color:white;
        }

        #hasilFrame{
            background:#b9d0bf;
            border-left:5px solid #28a745;
            border-radius:6px;
            padding:15px;
        }
        """)

    def tampilkan_data(self):

        nama = self.input_nama.text()
        nim = self.input_nim.text()
        kelas = self.input_kelas.text()
        gender = self.combo_gender.currentText()

        if nama == "" or nim == "" or kelas == "":
            QMessageBox.warning(self,"Error","Semua field harus diisi!")
            return

        hasil = f"""
<span style="font-weight:bold;color:#145c2e;">DATA BIODATA</span><br><br>
Nama: {nama}<br>
NIM: {nim}<br>
Kelas: {kelas}<br>
Jenis Kelamin: {gender}
"""

        self.label_hasil.setText(hasil)

    def reset_form(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.combo_gender.setCurrentIndex(0)
        self.label_hasil.setText("")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FormBiodata()
    window.show()
    sys.exit(app.exec())