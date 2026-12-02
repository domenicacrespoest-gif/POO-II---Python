import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QLineEdit, QTextEdit, QComboBox, QCheckBox,
    QRadioButton, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox,
    QVBoxLayout, QHBoxLayout, QFormLayout
)

# CREACION DE LA VENTANA PRINCIPAL
app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("SISTEMA DE REGISTRO DE SOCIOS")
ventana.resize(750, 680)

# CREACION DE CONTENEDOR PRINCIPAL
contenedor = QWidget()
columna = QVBoxLayout()

# TITULO
lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

# CAMPOS
formulario = QFormLayout()
txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese su cédula, tiene que tener obligatoriamente 10 dígitos")

txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese su nombre")

txt_telefono = QLineEdit()
txt_telefono.setPlaceholderText("Ingrese su teléfono")

txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese su dirección")
txt_direccion.setMaximumHeight(60)

cmb_tipo_cuenta = QComboBox()
cmb_tipo_cuenta.addItems(["Ahorros", "Corriente"])

fila_genero = QHBoxLayout()
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

chbx_terminos = QCheckBox("Acepto los términos y condiciones")

formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Teléfono:"), txt_telefono)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Tipo de cuenta:"), cmb_tipo_cuenta)
formulario.addRow(QLabel("Género:"), fila_genero)

columna.addLayout(formulario)
columna.addWidget(chbx_terminos)

# BOTONES
fila_botones = QHBoxLayout()
btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
btn_eliminar = QPushButton("Eliminar socio")

fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
fila_botones.addWidget(btn_eliminar)
columna.addLayout(fila_botones)

# TABLA Y TOTAL DE SOCIOS
tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Teléfono", "Tipo de cuenta", "Género", "Dirección"])
columna.addWidget(tabla)

lbl_total = QLabel("Total de socios registrados: 0")
columna.addWidget(lbl_total)


def actualizar_total():
    lbl_total.setText(f"Total de socios registrados: {tabla.rowCount()}")


def guardar_socio():
    cedula = txt_cedula.text().strip()
    nombre = txt_nombre.text().strip()
    telefono = txt_telefono.text().strip()
    direccion = txt_direccion.toPlainText().strip()
    tipo_cuenta = cmb_tipo_cuenta.currentText()

    if len(cedula) != 10 or not cedula.isdigit():
        QMessageBox.warning(
            ventana,
            "La cédula ingresada es inválida",
            "La cédula debe tener obligatoriamente 10 dígitos"
        )
        return

    if not nombre:
        QMessageBox.warning(
            ventana,
            "El nombre es obligatorio",
            "Por favor ingrese el nombre del socio"
        )
        return

    if not chbx_terminos.isChecked():
        QMessageBox.warning(
            ventana,
            "Términos y condiciones",
            "Debe aceptar los términos y condiciones para guardar"
        )
        return

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = "No especificado"

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(telefono))
    tabla.setItem(fila, 3, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 4, QTableWidgetItem(genero))
    tabla.setItem(fila, 5, QTableWidgetItem(direccion))

    actualizar_total()
    QMessageBox.information(ventana, "Registro exitoso", "Socio guardado correctamente")
    limpiar_formulario(mostrar_aviso=False)


def limpiar_formulario(mostrar_aviso=True):
    txt_cedula.clear()
    txt_nombre.clear()
    txt_telefono.clear()
    txt_direccion.clear()
    cmb_tipo_cuenta.setCurrentIndex(0)

    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)

    chbx_terminos.setChecked(False)

    if mostrar_aviso:
        QMessageBox.information(ventana, "Formulario limpio", "El formulario ha sido limpiado correctamente")


def eliminar_socio():
    fila = tabla.currentRow()
    if fila < 0:
        QMessageBox.warning(ventana, "Seleccionar socio", "Por favor seleccione un socio para eliminar")
        return
    tabla.removeRow(fila)
    actualizar_total()
    QMessageBox.information(ventana, "Socio eliminado", "El socio ha sido eliminado correctamente")


btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(lambda: limpiar_formulario(True))
btn_eliminar.clicked.connect(eliminar_socio)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())