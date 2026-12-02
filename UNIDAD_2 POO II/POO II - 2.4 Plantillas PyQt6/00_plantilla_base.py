# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(800,600)
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

#columna.addWidget(QLabel("Hola"))
#fila=QHBoxLayout()
#fila.addWidget(QLabel("POO II"))
#fila.addWidget(QLabel("Base de datos"))
#fila.addWidget(QLabel("Estadistica"))
#formulario=QFormLayout()
#formulario.addRow(QLabel("nombre"), QLineEdit())
#formulario.addRow(QLabel("apellido"), QLineEdit())
#columna.addLayout(fila)
#columna.addLayout(formulario)
#columna.addLayout(fila)


lbl_titulo = QLabel("sistema de registro de personas")
columna.addWidget(lbl_titulo)

formulario = QFormLayout()
txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_cedula = QLineEdit()
txt_celular = QLineEdit()

txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la direccion ")
txt_direccion.setMaximumHeight(100)

cbx_estado_civil = QComboBox()
cbx_estado_civil.addItems(
    ["Seleccionar opcion ", "casado", "soltero", "Divorciado", "Union Libre"]
)

rb_femenino = QRadioButton("Femenino")
rb_masculino = QRadioButton("Masculino")
rb_femenino.setChecked(True)

fila_radio = QHBoxLayout()
fila_radio.addWidget(rb_femenino)
fila_radio.addWidget(rb_masculino)

chk_terminos = QCheckBox("Acepto terminos y condiciones")

btn_guardar = QPushButton("Guardar")
btn_Limpiar = QPushButton("Limpiar")
tabla = QTableWidget(0,7)
tabla.setHorizontalHeaderLabels(["","",""])


def limpiar_campos():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_celular.clear()
    txt_direccion.clear()
    cbx_estado_civil.setCurrentIndex(0)
    rb_femenino.setChecked(True)
    chk_terminos.setChecked(False)


def Limpiar():
    limpiar_campos()
    QMessageBox.warning(ventana, "Advertencia", "Usted borro datos")


def guardar():
    nombre
    if not chk_terminos.isChecked():
        QMessageBox.warning(
            ventana, "Advertencia", "Debe aceptar los terminos y condiciones para guardar."
        )
        return

    genero = ""
    if rb_femenino.isChecked():
        genero = "Femenino"
    elif rb_masculino.isChecked():
        genero = "Masculino"
    else:
        genero = "No especificado"

    resumen = (
        f"Nombre: {txt_nombre.text()}\n"
        f"Apellido: {txt_apellido.text()}\n"
        f"Cedula: {txt_cedula.text()}\n"
        f"Celular: {txt_celular.text()}\n"
        f"Direccion: {txt_direccion.toPlainText()}\n"
        f"Estado civil: {cbx_estado_civil.currentText()}\n"
        f"Genero: {genero}\n"
        f"Acepto terminos: {'Sí' if chk_terminos.isChecked() else 'No'}"
    )

    QMessageBox.information(ventana, "Datos guardados", resumen)
    limpiar_campos()


btn_guardar.clicked.connect(guardar)
btn_Limpiar.clicked.connect(Limpiar)

formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Apellido:"), txt_apellido)
formulario.addRow(QLabel("cedula:"), txt_cedula)
formulario.addRow(QLabel("celular:"), txt_celular)
formulario.addRow(QLabel("direccion:"), txt_direccion)
formulario.addRow(QLabel("Estado civil"), cbx_estado_civil)
formulario.addRow(QLabel("Genero:"), fila_radio)
formulario.addRow(chk_terminos)

fila_botones = QHBoxLayout()
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_Limpiar)

columna.addLayout(formulario)
columna.addLayout(fila_botones)

# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())

