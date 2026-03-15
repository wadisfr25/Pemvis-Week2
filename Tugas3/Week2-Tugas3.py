# Nama  : Wadis Freandly
# NIM   : F1D02310094
# Kelas : D-2023

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QCheckBox
)
from PySide6.QtCore import Qt


class LoginForm(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")
        self.setFixedWidth(320)

        # HEADER
        self.title = QLabel("LOGIN")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setObjectName("title")

        # USERNAME
        self.label_user = QLabel("Username:")
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Masukkan username")

        # PASSWORD
        self.label_pass = QLabel("Password:")
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.Password)
        self.input_pass.setPlaceholderText("Masukkan password")

        # CHECKBOX
        self.checkbox = QCheckBox("Tampilkan Password")

        # BUTTON
        self.btn_login = QPushButton("Login")
        self.btn_reset = QPushButton("Reset")

        self.btn_login.setObjectName("btnLogin")
        self.btn_reset.setObjectName("btnReset")

        # RESULT
        self.result = QLabel("")
        self.result.setWordWrap(True)

        # BUTTON LAYOUT
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_login)
        button_layout.addWidget(self.btn_reset)

        # MAIN LAYOUT
        layout = QVBoxLayout()
        layout.setSpacing(10)

        layout.addWidget(self.title)
        layout.addWidget(self.label_user)
        layout.addWidget(self.input_user)
        layout.addWidget(self.label_pass)
        layout.addWidget(self.input_pass)
        layout.addWidget(self.checkbox)
        layout.addLayout(button_layout)
        layout.addWidget(self.result)

        self.setLayout(layout)

        # EVENT
        self.checkbox.stateChanged.connect(self.toggle_password)
        self.btn_login.clicked.connect(self.login)
        self.btn_reset.clicked.connect(self.reset)

        # STYLE
        self.setStyleSheet("""

        QWidget{
            background:#f2f2f2;
            font-family:Segoe UI;
            font-size:12px;
        }

        #title{
            background:#8e44ad;
            color:white;
            padding:10px;
            border-radius:6px;
            font-weight:bold;
        }

        QLabel{
            color:black;
        }

        QCheckBox{
            color:black;
            spacing:6px;
        }
                    
        QLineEdit{
            border:2px solid #28a745;
            border-radius:6px;
            padding:6px;
            background:#eaf7ea;
            color:black;
        }
                           
        #btnLogin{
            background:#27ae60;
            color:white;
            border-radius:6px;
            padding:8px;
            font-weight:bold;
        }

        #btnReset{
            background:#95a5a6;
            color:white;
            border-radius:6px;
            padding:8px;
            font-weight:bold;
        }

        """)

    def toggle_password(self):

        if self.checkbox.isChecked():
            self.input_pass.setEchoMode(QLineEdit.Normal)
        else:
            self.input_pass.setEchoMode(QLineEdit.Password)

    def login(self):

        username = self.input_user.text()
        password = self.input_pass.text()

        if username == "admin" and password == "admin":

            self.result.setStyleSheet("""
            background:#d4edda;
            border-left:5px solid #28a745;
            padding:10px;
            border-radius:5px;
            """)

            self.result.setText("Login berhasil! Selamat datang, admin.")

        else:

            self.result.setStyleSheet("""
            background:#f8d7da;
            border-left:5px solid #e74c3c;
            padding:10px;
            border-radius:5px;
            """)

            self.result.setText("Login gagal! Username atau password salah.")

    def reset(self):

        self.input_user.clear()
        self.input_pass.clear()
        self.result.clear()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = LoginForm()
    window.show()

    sys.exit(app.exec())