"""
interfaz.py - Entrega Final (DataLab Hub)
Ventana PyQt5. Aqui NO hay logica de analisis: cada boton llama a una funcion
de analisis.py, archivos.py o visualizacion.py y la interfaz solo muestra
el resultado.
"""
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QFrame, QVBoxLayout, QHBoxLayout, QGridLayout,
    QGroupBox, QTabWidget, QLabel, QLineEdit, QPushButton, QComboBox,
    QTableWidget, QTableWidgetItem, QAbstractItemView, QListWidget,
    QMessageBox, QInputDialog, QFileDialog,
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure

import analisis
import archivos
import visualizacion

NOMBRE_PROYECTO = "DataLab Hub - Mundiales de la FIFA"
NOMBRE_GRUPO = "Grupo ___"          # <- escribir aqui el nombre del grupo
ARCHIVO_DATOS = "fifa_completo.csv"

# Colores y estilos de la ventana (QSS, parecido a CSS)
ESTILO = """
QWidget { color: #1f2933; font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif; font-size: 10pt; }
QWidget#central { background: #f4f6f8; }
QFrame#cabecera { background: #1D9E75; border-radius: 10px; }
QLabel#titulo { color: white; font-size: 20pt; font-weight: bold; background: transparent; }
QLabel#subtitulo { color: #e1f5ee; background: transparent; }
QTabWidget::pane { border: 1px solid #d5dbe1; border-radius: 8px; background: white; top: -1px; }
QTabBar::tab { background: #e8ecef; padding: 8px 16px; margin-right: 2px;
               border-top-left-radius: 8px; border-top-right-radius: 8px; }
QTabBar::tab:selected { background: white; color: #0f6e56; font-weight: bold; }
QGroupBox { border: 1px solid #d5dbe1; border-radius: 8px; margin-top: 14px; padding: 10px; background: #fafbfc; font-weight: bold; }
QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 4px; color: #0f6e56; }
QLineEdit, QComboBox { border: 1px solid #c3cbd3; border-radius: 6px; padding: 5px 8px; background: white; font-weight: normal; }
QLineEdit:focus, QComboBox:focus { border: 1px solid #1D9E75; }
QPushButton { background: #1D9E75; color: white; border: none; border-radius: 6px; padding: 7px 16px; font-weight: bold; }
QPushButton:hover { background: #0f6e56; }
QPushButton#secundario { background: white; color: #0f6e56; border: 1px solid #1D9E75; }
QPushButton#secundario:hover { background: #e1f5ee; }
QPushButton#peligro { background: #c0392b; }
QPushButton#peligro:hover { background: #962d22; }
QTableWidget { border: 1px solid #d5dbe1; gridline-color: #e6eaee; background: white;
               alternate-background-color: #f4faf7; selection-background-color: #bfe8d9; selection-color: #11302a; }
QHeaderView::section { background: #e1f5ee; color: #0f6e56; padding: 6px; border: none;
                       border-right: 1px solid #cfe9df; font-weight: bold; }
QListWidget { border: 1px solid #d5dbe1; border-radius: 6px; background: white; }
QStatusBar { color: #4b5563; }
QFrame#tarjeta { background: #e1f5ee; border-radius: 10px; }
QLabel#numero { color: #0f6e56; font-size: 24pt; font-weight: bold; background: transparent; }
QLabel#etiqueta { color: #4b5563; background: transparent; }
QLabel#seccion { font-weight: bold; color: #0f6e56; }
"""


# ----------------------------------------------------------------------
# Funciones auxiliares para mostrar datos
# ----------------------------------------------------------------------

def crear_tabla():
    """Crea una tabla de solo lectura."""
    tabla = QTableWidget()
    tabla.setEditTriggers(QAbstractItemView.NoEditTriggers)
    tabla.setAlternatingRowColors(True)
    tabla.verticalHeader().setVisible(False)
    tabla.horizontalHeader().setStretchLastSection(True)
    return tabla


def llenar_tabla(tabla, filas):
    """Muestra una lista de diccionarios en una tabla."""
    tabla.clear()
    tabla.setRowCount(len(filas))
    if len(filas) == 0:
        tabla.setColumnCount(0)
        return
    columnas = list(max(filas, key=len).keys())
    tabla.setColumnCount(len(columnas))
    tabla.setHorizontalHeaderLabels([str(c) for c in columnas])
    for i, fila in enumerate(filas):
        for j, columna in enumerate(columnas):
            tabla.setItem(i, j, QTableWidgetItem(str(fila.get(columna, ""))))
    tabla.resizeColumnsToContents()


def crear_canvas():
    """Crea un lienzo de Matplotlib para incrustar en la ventana."""
    return FigureCanvasQTAgg(Figure(figsize=(5, 4), dpi=100))


def crear_tarjeta(valor, texto):
    """Cuadro con un numero grande y una etiqueta debajo."""
    tarjeta = QFrame()
    tarjeta.setObjectName("tarjeta")
    caja = QVBoxLayout(tarjeta)
    numero = QLabel(str(valor))
    numero.setObjectName("numero")
    numero.setAlignment(Qt.AlignCenter)
    etiqueta = QLabel(texto)
    etiqueta.setObjectName("etiqueta")
    etiqueta.setAlignment(Qt.AlignCenter)
    caja.addWidget(numero)
    caja.addWidget(etiqueta)
    return tarjeta


def poner_valor(tarjeta, valor):
    """Cambia el numero grande de una tarjeta."""
    tarjeta.findChild(QLabel, "numero").setText(str(valor))


def guardar_grafico(padre, figura, nombre_sugerido):
    """Pide una ruta y guarda la figura como imagen (png, pdf o svg)."""
    sugerido = archivos.limpiar_nombre(nombre_sugerido, "png") + ".png"
    ruta, _ = QFileDialog.getSaveFileName(
        padre, "Guardar gráfico", sugerido,
        "Imagen PNG (*.png);;Documento PDF (*.pdf);;Imagen SVG (*.svg)")
    if ruta == "":
        return
    visualizacion.guardar_figura(figura, ruta)
    QMessageBox.information(padre, "Guardar gráfico", "Gráfico guardado en:\n" + ruta)


# ----------------------------------------------------------------------
# Panel de grafico: lista de seleccion + boton de guardar + grafico
# ----------------------------------------------------------------------

class PanelGrafico(QWidget):

    def __init__(self, df, grafico_inicial):
        super().__init__()
        self.df = df
        caja = QVBoxLayout(self)

        fila = QHBoxLayout()
        self.combo = QComboBox()
        self.combo.addItems(visualizacion.nombres_graficos())
        self.combo.setCurrentText(grafico_inicial)
        self.combo.currentTextChanged.connect(self.dibujar)
        boton = QPushButton("Guardar gráfico...")
        boton.setObjectName("secundario")
        boton.clicked.connect(self.guardar)
        fila.addWidget(self.combo, 1)
        fila.addWidget(boton)

        self.canvas = crear_canvas()
        caja.addLayout(fila)
        caja.addWidget(self.canvas)
        self.dibujar()

    def dibujar(self):
        visualizacion.dibujar_grafico(self.canvas.figure, self.df, self.combo.currentText())
        self.canvas.draw()

    def guardar(self):
        guardar_grafico(self, self.canvas.figure, self.combo.currentText())


# ----------------------------------------------------------------------
# Ventana principal
# ----------------------------------------------------------------------

class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()
        # Datos: se cargan con Pandas y se pasan al formato de analisis.py
        self.df = visualizacion.cargar_con_pandas(ARCHIVO_DATOS)
        self.registros = visualizacion.a_registros(self.df)
        archivos.guardar_resumen(analisis.generar_resumen(self.registros))
        self.campo_equipos = analisis.campos_texto(self.registros)[0]

        # Ultimo resultado mostrado (lo usan los botones de guardar y exportar)
        self.resultado_actual = []
        self.nombre_sugerido = "resultado"
        # Equipos de la ultima comparacion (para redibujar al cambiar de campo)
        self.equipos_comparados = []

        self.setStyleSheet(ESTILO)
        self.setWindowTitle(NOMBRE_PROYECTO + " - " + NOMBRE_GRUPO)
        self.resize(1100, 760)
        self.construir_interfaz()
        self.statusBar().showMessage(
            "Dataset cargado: " + ARCHIVO_DATOS + " (" + str(len(self.registros)) + " registros)")

    # ------------------------------------------------------------------
    # Construccion de la interfaz
    # ------------------------------------------------------------------

    def construir_interfaz(self):
        central = QWidget()
        central.setObjectName("central")
        layout = QVBoxLayout(central)
        layout.setContentsMargins(14, 14, 14, 10)
        layout.setSpacing(10)

        cabecera = QFrame()
        cabecera.setObjectName("cabecera")
        caja = QVBoxLayout(cabecera)
        caja.setContentsMargins(18, 12, 18, 12)
        titulo = QLabel(NOMBRE_PROYECTO)
        titulo.setObjectName("titulo")
        subtitulo = QLabel(NOMBRE_GRUPO + "   |   Programación de Computadores 2026-2")
        subtitulo.setObjectName("subtitulo")
        caja.addWidget(titulo)
        caja.addWidget(subtitulo)
        layout.addWidget(cabecera)

        self.tabs = QTabWidget()
        self.tabs.addTab(self.crear_tab_consultas(), "Consultas")
        self.tabs.addTab(self.crear_tab_comparar(), "Comparar equipos")
        self.tabs.addTab(self.crear_tab_graficos(), "Gráficos")
        self.tabs.addTab(self.crear_tab_resumen(), "Resumen")
        self.tabs.addTab(self.crear_tab_historial(), "Historial")
        self.tabs.addTab(self.crear_tab_guardados(), "Resultados guardados")
        self.tabs.currentChanged.connect(self.al_cambiar_tab)
        layout.addWidget(self.tabs)

        # Botones generales
        barra = QHBoxLayout()
        btn_guardar = QPushButton("Guardar resultado...")
        btn_guardar.setObjectName("secundario")
        btn_guardar.clicked.connect(self.on_guardar)
        btn_exportar = QPushButton("Exportar a CSV...")
        btn_exportar.setObjectName("secundario")
        btn_exportar.clicked.connect(self.on_exportar)
        btn_salir = QPushButton("Salir")
        btn_salir.setObjectName("peligro")
        btn_salir.clicked.connect(self.close)
        barra.addWidget(btn_guardar)
        barra.addWidget(btn_exportar)
        barra.addStretch()
        barra.addWidget(btn_salir)
        layout.addLayout(barra)

        self.setCentralWidget(central)

    def crear_tab_consultas(self):
        tab = QWidget()
        principal = QVBoxLayout(tab)
        rejilla = QGridLayout()

        # Buscar
        caja = QGroupBox("Buscar")
        fila = QHBoxLayout(caja)
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Equipo, año...")
        self.txt_buscar.returnPressed.connect(self.on_buscar)
        btn = QPushButton("Buscar")
        btn.clicked.connect(self.on_buscar)
        fila.addWidget(self.txt_buscar)
        fila.addWidget(btn)
        rejilla.addWidget(caja, 0, 0)

        # Estadisticas basicas (de todo el dataset o de un equipo)
        caja = QGroupBox("Estadísticas básicas")
        fila = QHBoxLayout(caja)
        self.cmb_estadisticas = QComboBox()
        self.cmb_estadisticas.addItems(analisis.campos_numericos(self.registros))
        self.cmb_equipo_stats = QComboBox()
        self.cmb_equipo_stats.setMaxVisibleItems(15)
        self.cmb_equipo_stats.addItem("Todos")
        self.cmb_equipo_stats.addItems(
            sorted(analisis.valores_unicos(self.registros, self.campo_equipos)))
        btn = QPushButton("Calcular")
        btn.clicked.connect(self.on_estadisticas)
        fila.addWidget(self.cmb_estadisticas)
        fila.addWidget(self.cmb_equipo_stats)
        fila.addWidget(btn)
        rejilla.addWidget(caja, 0, 1)

        # Filtrar por condicion
        caja = QGroupBox("Filtrar: campo mayor que...")
        fila = QHBoxLayout(caja)
        self.cmb_filtro = QComboBox()
        self.cmb_filtro.addItems(analisis.campos_numericos(self.registros))
        self.txt_filtro = QLineEdit()
        self.txt_filtro.setPlaceholderText("Valor")
        self.txt_filtro.returnPressed.connect(self.on_filtrar)
        btn = QPushButton("Filtrar")
        btn.clicked.connect(self.on_filtrar)
        fila.addWidget(self.cmb_filtro)
        fila.addWidget(self.txt_filtro)
        fila.addWidget(btn)
        rejilla.addWidget(caja, 1, 0)

        # Agrupar por categoria
        caja = QGroupBox("Agrupar por categoría")
        fila = QHBoxLayout(caja)
        self.cmb_agrupar = QComboBox()
        campos = analisis.campos_texto(self.registros)
        if "Year" in self.registros[0]:
            campos.append("Year")
        self.cmb_agrupar.addItems(campos)
        btn = QPushButton("Agrupar")
        btn.clicked.connect(self.on_agrupar)
        fila.addWidget(self.cmb_agrupar)
        fila.addWidget(btn)
        rejilla.addWidget(caja, 1, 1)

        rejilla.setColumnStretch(0, 1)
        rejilla.setColumnStretch(1, 1)
        principal.addLayout(rejilla)
        self.tabla_consultas = crear_tabla()
        principal.addWidget(self.tabla_consultas)
        return tab

    def crear_tab_comparar(self):
        tab = QWidget()
        principal = QVBoxLayout(tab)

        fila = QHBoxLayout()
        self.txt_equipo_a = QLineEdit()
        self.txt_equipo_a.setPlaceholderText("Primer equipo (ej. Brazil)")
        self.txt_equipo_b = QLineEdit()
        self.txt_equipo_b.setPlaceholderText("Segundo equipo (ej. Germany)")
        self.txt_equipo_b.returnPressed.connect(self.on_comparar)
        btn = QPushButton("Comparar")
        btn.clicked.connect(self.on_comparar)
        fila.addWidget(self.txt_equipo_a)
        fila.addWidget(self.txt_equipo_b)
        fila.addWidget(btn)
        principal.addLayout(fila)

        self.tabla_comparar = crear_tabla()
        self.tabla_comparar.setFixedHeight(110)
        principal.addWidget(self.tabla_comparar)

        # Lista para elegir que campo se grafica, justo encima del grafico
        fila = QHBoxLayout()
        etiqueta = QLabel("Graficar por mundial:")
        etiqueta.setObjectName("seccion")
        self.cmb_campo_comparar = QComboBox()
        for campo in analisis.campos_numericos(self.registros):
            if campo not in analisis.CAMPOS_SIN_PROMEDIO:
                self.cmb_campo_comparar.addItem(campo)
        self.cmb_campo_comparar.currentTextChanged.connect(self.redibujar_comparacion)
        btn_guardar = QPushButton("Guardar gráfico...")
        btn_guardar.setObjectName("secundario")
        btn_guardar.clicked.connect(self.on_guardar_grafico_comparar)
        fila.addWidget(etiqueta)
        fila.addWidget(self.cmb_campo_comparar, 1)
        fila.addWidget(btn_guardar)
        principal.addLayout(fila)

        self.canvas_comparar = crear_canvas()
        visualizacion.dibujar_vacio(self.canvas_comparar.figure,
                                    "Compara dos equipos para ver su evolución")
        principal.addWidget(self.canvas_comparar)
        return tab

    def crear_tab_graficos(self):
        tab = QWidget()
        fila = QHBoxLayout(tab)
        nombres = visualizacion.nombres_graficos()
        self.panel_izquierdo = PanelGrafico(self.df, nombres[0])    # barras: top 4
        self.panel_derecho = PanelGrafico(self.df, nombres[4])      # linea: goles por partido
        fila.addWidget(self.panel_izquierdo)
        fila.addWidget(self.panel_derecho)
        return tab

    def crear_tab_resumen(self):
        """Resumen general (de resumen.json) a la izquierda y el detalle de
        un mundial a elegir a la derecha."""
        resumen = archivos.cargar_resumen()

        tab = QWidget()
        principal = QHBoxLayout(tab)

        # Izquierda: resumen de todo el dataset
        izquierda = QVBoxLayout()
        fila = QHBoxLayout()
        fila.addWidget(crear_tarjeta(resumen["total"], "registros"))
        fila.addWidget(crear_tarjeta(resumen["mundiales"], "mundiales"))
        fila.addWidget(crear_tarjeta(resumen["valores_unicos"][self.campo_equipos], "equipos distintos"))
        izquierda.addLayout(fila)
        titulo = QLabel("Valor máximo y mínimo de cada campo numérico")
        titulo.setObjectName("seccion")
        izquierda.addWidget(titulo)
        tabla = crear_tabla()
        llenar_tabla(tabla, visualizacion.resumen_a_filas(resumen))
        izquierda.addWidget(tabla)
        principal.addLayout(izquierda, 3)

        # Derecha: un mundial en detalle
        caja = QGroupBox("Un mundial en detalle")
        derecha = QVBoxLayout(caja)
        self.cmb_mundial = QComboBox()
        self.cmb_mundial.addItems([str(a) for a in visualizacion.lista_anios(self.df)])
        self.cmb_mundial.currentTextChanged.connect(self.actualizar_mundial)
        derecha.addWidget(self.cmb_mundial)
        fila = QHBoxLayout()
        self.tarjeta_equipos = crear_tarjeta("", "equipos")
        self.tarjeta_goles = crear_tarjeta("", "goles")
        self.tarjeta_gpp = crear_tarjeta("", "goles por partido")
        fila.addWidget(self.tarjeta_equipos)
        fila.addWidget(self.tarjeta_goles)
        fila.addWidget(self.tarjeta_gpp)
        derecha.addLayout(fila)
        podio = QLabel("Podio")
        podio.setObjectName("seccion")
        derecha.addWidget(podio)
        self.tabla_podio = crear_tabla()
        self.tabla_podio.setFixedHeight(130)
        derecha.addWidget(self.tabla_podio)
        derecha.addStretch()
        principal.addWidget(caja, 2)

        self.actualizar_mundial()
        return tab

    def crear_tab_historial(self):
        tab = QWidget()
        principal = QVBoxLayout(tab)
        self.tabla_historial = crear_tabla()
        btn = QPushButton("Borrar historial")
        btn.setObjectName("peligro")
        btn.clicked.connect(self.on_borrar_historial)
        fila = QHBoxLayout()
        fila.addStretch()
        fila.addWidget(btn)
        principal.addWidget(self.tabla_historial)
        principal.addLayout(fila)
        return tab

    def crear_tab_guardados(self):
        tab = QWidget()
        principal = QVBoxLayout(tab)
        fila = QHBoxLayout()
        self.lista_guardados = QListWidget()
        self.lista_guardados.setMaximumHeight(120)
        botones = QVBoxLayout()
        btn_cargar = QPushButton("Cargar seleccionado")
        btn_cargar.clicked.connect(self.on_cargar_guardado)
        btn_actualizar = QPushButton("Actualizar lista")
        btn_actualizar.clicked.connect(self.actualizar_guardados)
        botones.addWidget(btn_cargar)
        botones.addWidget(btn_actualizar)
        botones.addStretch()
        fila.addWidget(self.lista_guardados)
        fila.addLayout(botones)
        principal.addLayout(fila)
        self.tabla_guardados = crear_tabla()
        principal.addWidget(self.tabla_guardados)
        self.actualizar_guardados()
        return tab

    # ------------------------------------------------------------------
    # Mostrar resultados
    # ------------------------------------------------------------------

    def mostrar(self, tabla, filas, nombre):
        """Muestra `filas` en `tabla` y las deja como resultado actual."""
        self.resultado_actual = filas
        self.nombre_sugerido = nombre
        llenar_tabla(tabla, filas)
        self.statusBar().showMessage(str(len(filas)) + " filas mostradas")

    def al_cambiar_tab(self, indice):
        nombre = self.tabs.tabText(indice)
        if nombre == "Historial":
            self.actualizar_historial()
        elif nombre == "Resultados guardados":
            self.actualizar_guardados()

    # ------------------------------------------------------------------
    # Consultas (Entrega 1 y 2): cada una llama a analisis.py y registra
    # la consulta en el historial con archivos.py
    # ------------------------------------------------------------------

    def on_buscar(self):
        termino = self.txt_buscar.text().strip()
        if termino == "":
            QMessageBox.warning(self, "Buscar", "Escribe un término para buscar.")
            return
        encontrados = analisis.buscar(self.registros, termino)
        archivos.registrar_consulta("buscar: " + termino, len(encontrados))
        self.mostrar(self.tabla_consultas, encontrados, "busqueda_" + termino)

    def on_estadisticas(self):
        campo = self.cmb_estadisticas.currentText()
        equipo = self.cmb_equipo_stats.currentText()
        if equipo == "Todos":
            datos = self.registros
        else:
            datos = analisis.filtrar_igual(self.registros, self.campo_equipos, equipo)
        stats = analisis.calcular_estadisticas(datos, campo)

        resultado = {"equipo": equipo}
        resultado.update(stats)
        archivos.registrar_consulta("estadisticas: " + campo + " (" + equipo + ")", stats["registros"])
        self.mostrar(self.tabla_consultas, archivos.a_filas(resultado),
                     "estadisticas_" + campo + "_" + equipo)

    def on_filtrar(self):
        campo = self.cmb_filtro.currentText()
        limite = archivos.convertir_valor(self.txt_filtro.text())
        if isinstance(limite, str):
            QMessageBox.warning(self, "Filtrar", "Debes escribir un número.")
            return
        resultado = analisis.filtrar_mayor_que(self.registros, campo, limite)
        archivos.registrar_consulta(campo + " mayor que " + str(limite), len(resultado))
        self.mostrar(self.tabla_consultas, resultado, "filtro_" + campo + "_mayor_" + str(limite))

    def on_agrupar(self):
        campo = self.cmb_agrupar.currentText()
        grupos = analisis.agrupar_por_categoria(self.registros, campo)
        archivos.registrar_consulta("agrupar por " + campo, len(grupos))
        self.mostrar(self.tabla_consultas, grupos, "agrupado_" + campo)

    # ------------------------------------------------------------------
    # Comparar equipos
    # ------------------------------------------------------------------

    def on_comparar(self):
        equipo_a = self.txt_equipo_a.text().strip()
        equipo_b = self.txt_equipo_b.text().strip()
        if equipo_a == "" or equipo_b == "":
            QMessageBox.warning(self, "Comparar", "Escribe los dos equipos.")
            return
        comparacion = analisis.comparar_grupos(self.registros, self.campo_equipos, equipo_a, equipo_b)
        total = comparacion[0]["registros"] + comparacion[1]["registros"]
        archivos.registrar_consulta("comparar: " + equipo_a + " vs " + equipo_b, total)
        self.mostrar(self.tabla_comparar, comparacion, "comparar_" + equipo_a + "_vs_" + equipo_b)

        self.equipos_comparados = [equipo_a, equipo_b]
        self.redibujar_comparacion()

        if comparacion[0]["registros"] == 0 or comparacion[1]["registros"] == 0:
            QMessageBox.information(
                self, "Comparar",
                "Uno de los dos equipos no aparece en el dataset. "
                "Usa la búsqueda para ver cómo se llama.")

    def redibujar_comparacion(self):
        """Dibuja el grafico de los equipos comparados con el campo elegido."""
        if len(self.equipos_comparados) == 0:
            return
        figura = self.canvas_comparar.figure
        figura.clear()
        visualizacion.dibujar_evolucion(figura, self.df, self.equipos_comparados,
                                        self.cmb_campo_comparar.currentText())
        self.canvas_comparar.draw()

    def on_guardar_grafico_comparar(self):
        if len(self.equipos_comparados) == 0:
            QMessageBox.information(self, "Guardar gráfico", "Primero compara dos equipos.")
            return
        nombre = "comparar_" + self.cmb_campo_comparar.currentText()
        guardar_grafico(self, self.canvas_comparar.figure, nombre)

    # ------------------------------------------------------------------
    # Resumen, historial y resultados guardados
    # ------------------------------------------------------------------

    def actualizar_mundial(self):
        """Muestra los datos del mundial elegido en la pestana Resumen."""
        anio = int(self.cmb_mundial.currentText())
        datos = visualizacion.resumen_mundial(self.df, anio)
        poner_valor(self.tarjeta_equipos, datos["equipos"])
        poner_valor(self.tarjeta_goles, datos["goles"])
        poner_valor(self.tarjeta_gpp, datos["goles_por_partido"])
        llenar_tabla(self.tabla_podio, datos["podio"])

    def actualizar_historial(self):
        entradas = archivos.leer_historial()
        filas = [{"fecha": e[0], "consulta": e[1], "resultados": e[2]} for e in entradas]
        self.mostrar(self.tabla_historial, filas, "historial")

    def on_borrar_historial(self):
        if len(archivos.leer_historial()) == 0:
            QMessageBox.information(self, "Historial", "El historial ya está vacío.")
            return
        respuesta = QMessageBox.question(
            self, "Borrar historial",
            "¿Seguro que quieres borrar todo el historial?\nEsta acción no se puede deshacer.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if respuesta == QMessageBox.Yes:
            archivos.borrar_historial()
            self.actualizar_historial()
            self.statusBar().showMessage("Historial borrado")

    def actualizar_guardados(self):
        self.lista_guardados.clear()
        self.lista_guardados.addItems(archivos.listar_resultados())

    def on_cargar_guardado(self):
        item = self.lista_guardados.currentItem()
        if item is None:
            QMessageBox.information(self, "Resultados guardados", "Selecciona un archivo de la lista.")
            return
        datos = archivos.cargar_resultado(item.text())
        filas = datos if isinstance(datos, list) else archivos.a_filas(datos)
        self.mostrar(self.tabla_guardados, filas, item.text().split(".")[0])

    # ------------------------------------------------------------------
    # Botones generales: guardar y exportar
    # ------------------------------------------------------------------

    def on_guardar(self):
        if len(self.resultado_actual) == 0:
            QMessageBox.information(self, "Guardar", "Todavía no hay un resultado para guardar.")
            return
        formato, ok = QInputDialog.getItem(
            self, "Guardar resultado", "Formato:", ["csv", "json"], 0, False)
        if not ok:
            return
        nombre, ok = QInputDialog.getText(
            self, "Guardar resultado", "Nombre del archivo:", text=self.nombre_sugerido)
        if not ok:
            return
        ruta = archivos.guardar_resultado(nombre, formato, self.resultado_actual)
        self.actualizar_guardados()
        QMessageBox.information(self, "Guardar", "Guardado en:\n" + ruta)

    def on_exportar(self):
        if len(self.resultado_actual) == 0:
            QMessageBox.information(self, "Exportar", "Todavía no hay un resultado para exportar.")
            return
        ruta, _ = QFileDialog.getSaveFileName(
            self, "Exportar a CSV", self.nombre_sugerido + ".csv", "Archivos CSV (*.csv)")
        if ruta == "":
            return
        archivos.guardar_csv(ruta, self.resultado_actual)
        self.statusBar().showMessage("Exportado a " + ruta)