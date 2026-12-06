"""
DataLab Hub - Entrega Final
main.py solo lanza la interfaz grafica. Toda la logica de analisis esta en
analisis.py, la lectura/escritura de archivos en archivos.py, los graficos
en visualizacion.py y la ventana en interfaz.py.
"""
import sys
from PyQt5.QtWidgets import QApplication

from interfaz import VentanaPrincipal


def main():
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec_())


main()