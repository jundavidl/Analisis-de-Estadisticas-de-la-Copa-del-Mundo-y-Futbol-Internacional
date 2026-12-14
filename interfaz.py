"""
interfaz.py - Entrega Final (DataLab Hub)
Ventana PyQt5. Aqui NO hay logica de analisis: cada boton llama a una funcion
de analisis.py, archivos.py o visualizacion.py y la interfaz solo muestra
el resultado.
"""
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QBrush, QFont
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QFrame, QVBoxLayout, QHBoxLayout, QGridLayout,
    QGroupBox, QTabWidget, QLabel, QLineEdit, QPushButton, QComboBox,
    QShortcut, QApplication,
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

NOMBRES_PAISES = {
    "Algeria": "Argelia", "Angola": "Angola", "Argentina": "Argentina",
    "Australia": "Australia", "Austria": "Austria", "Belgium": "Bélgica",
    "Bolivia": "Bolivia", "Bosnia and Herzegovina": "Bosnia y Herzegovina",
    "Brazil": "Brasil", "Bulgaria": "Bulgaria", "Cameroon": "Camerún",
    "Canada": "Canadá", "Chile": "Chile", "China PR": "China",
    "Colombia": "Colombia", "Costa Rica": "Costa Rica", "Croatia": "Croacia",
    "Cuba": "Cuba", "Czech Republic": "República Checa", "Czechoslovakia": "Checoslovaquia",
    "Denmark": "Dinamarca", "Dutch East Indies": "Indias Orientales Neerlandesas",
    "East Germany": "Alemania Oriental", "Ecuador": "Ecuador", "Egypt": "Egipto",
    "El Salvador": "El Salvador", "England": "Inglaterra", "FR Yugoslavia": "República Federal de Yugoslavia",
    "France": "Francia", "Germany": "Alemania", "Ghana": "Ghana", "Greece": "Grecia",
    "Haiti": "Haití", "Honduras": "Honduras", "Hungary": "Hungría", "Iceland": "Islandia",
    "Iran": "Irán", "Iraq": "Irak", "Israel": "Israel", "Italy": "Italia",
    "Ivory Coast": "Costa de Marfil", "Jamaica": "Jamaica", "Japan": "Japón",
    "Kuwait": "Kuwait", "Mexico": "México", "Morocco": "Marruecos",
    "Netherlands": "Países Bajos", "New Zealand": "Nueva Zelanda", "Nigeria": "Nigeria",
    "North Korea": "Corea del Norte", "Northern Ireland": "Irlanda del Norte", "Norway": "Noruega",
    "Panama": "Panamá", "Paraguay": "Paraguay", "Peru": "Perú", "Poland": "Polonia",
    "Portugal": "Portugal", "Qatar": "Catar", "Republic of Ireland": "Irlanda",
    "Romania": "Rumanía", "Russia": "Rusia", "Saudi Arabia": "Arabia Saudita",
    "Scotland": "Escocia", "Senegal": "Senegal", "Serbia": "Serbia",
    "Serbia and Montenegro": "Serbia y Montenegro", "Slovakia": "Eslovaquia", "Slovenia": "Eslovenia",
    "South Africa": "Sudáfrica", "South Korea": "Corea del Sur", "Soviet Union": "Unión Soviética",
    "Spain": "España", "Sweden": "Suecia", "Switzerland": "Suiza", "Togo": "Togo",
    "Trinidad and Tobago": "Trinidad y Tobago", "Tunisia": "Túnez", "Turkey": "Turquía",
    "USA": "Estados Unidos", "Ukraine": "Ucrania", "United Arab Emirates": "Emiratos Árabes Unidos",
    "Uruguay": "Uruguay", "Wales": "Gales", "West Germany": "Alemania Occidental",
    "Yugoslavia": "Yugoslavia", "Zaire": "Zaire",
}


def nombre_pais_visible(nombre):
    return NOMBRES_PAISES.get(str(nombre), str(nombre))


ETIQUETAS_CAMPOS = {
    "Year": "Año",
    "Position": "Posición",
    "Team": "Selección",
    "Games Played": "Partidos jugados",
    "Win": "Victorias",
    "Draw": "Empates",
    "Loss": "Derrotas",
    "Goals For": "Goles a favor",
    "Goals Against": "Goles en contra",
    "Goal Difference": "Diferencia de goles",
    "Points": "Puntos",
    "campo": "Campo",
    "grupo": "Grupo",
    "registros": "Registros",
    "maximo": "Máximo",
    "minimo": "Mínimo",
    "promedio": "Promedio",
    "valor": "Valor",
    "cantidad": "Cantidad",
    "equipo": "Equipo",
    "fecha": "Fecha",
    "consulta": "Consulta",
    "resultados": "Resultados",
}

# Colores y estilos de la ventana (QSS, parecido a CSS)
ESTILO = """
QWidget {
    color: #172033;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 10pt;
}
QWidget#central {
    background: #f2f5f9;
}
QFrame#sidebar {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #17243a, stop:1 #0f1b2d);
    border: none;
}
QLabel#sidebarBrand {
    color: #ffffff;
    background: transparent;
    font-size: 14pt;
    font-weight: bold;
}
QLabel#sidebarMark {
    color: #79a9d8;
    background: transparent;
    font-size: 8pt;
    font-weight: bold;
}
QLabel#sidebarGroup {
    color: #bac5d5;
    background: transparent;
    font-size: 9pt;
}
QListWidget#navegacion {
    border: none;
    background: transparent;
    padding: 4px;
}
QListWidget#navegacion::item {
    color: #d9e2ef;
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 11px 12px;
    margin: 3px 0;
}
QListWidget#navegacion::item:hover {
    background: #29415f;
    color: #ffffff;
}
QListWidget#navegacion::item:selected {
    background: #edf3fa;
    color: #17243a;
    font-weight: bold;
}
QFrame#pageHeader {
    background: #ffffff;
    border: 1px solid #dde6ef;
    border-left: 4px solid #d7a64a;
    border-radius: 8px;
}
QLabel#pageTitle {
    color: #1b2c48;
    background: transparent;
    font-size: 17pt;
    font-weight: bold;
}
QLabel#pageSubtitle {
    color: #718096;
    background: transparent;
    font-size: 9pt;
}
QFrame#panel {
    background: #ffffff;
    border: 1px solid #dfe6ef;
    border-radius: 8px;
}
QLabel#panelTitle {
    color: #29415f;
    background: transparent;
    font-size: 11pt;
    font-weight: bold;
}
QLabel#metricValue {
    color: #17243a;
    background: transparent;
    font-size: 22pt;
    font-weight: bold;
}
QLabel#metricLabel {
    color: #718096;
    background: transparent;
    font-size: 9pt;
}
QFrame#cabecera {
    background: #17243a;
    border: 1px solid #29415f;
    border-radius: 8px;
}
QLabel#marca {
    color: #79a9d8;
    background: transparent;
    font-size: 8pt;
    font-weight: bold;
}
QLabel#titulo {
    color: #ffffff;
    font-size: 20pt;
    font-weight: bold;
    background: transparent;
}
QLabel#subtitulo {
    color: #bac5d5;
    background: transparent;
    font-size: 9pt;
}
QLabel#estado_dataset {
    color: #eef4fb;
    background: #29415f;
    border: 1px solid #3b5d82;
    border-radius: 6px;
    padding: 7px 10px;
    font-weight: bold;
}
QTabWidget::pane {
    border: none;
    background: transparent;
}
QTabWidget::tab-bar {
    alignment: left;
}
QTabBar::tab {
    background: transparent;
    color: #64748b;
    border: none;
    border-bottom: 3px solid transparent;
    padding: 10px 16px;
    margin-right: 4px;
    min-width: 92px;
}
QTabBar::tab:hover {
    color: #315f91;
    background: #edf3fa;
}
QTabBar::tab:selected {
    color: #17243a;
    border-bottom: 3px solid #3d73dd;
    font-weight: bold;
}
QGroupBox {
    border: 1px solid #dfe6ef;
    border-radius: 8px;
    margin-top: 14px;
    padding: 12px 10px 10px 10px;
    background: #ffffff;
    font-weight: bold;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 6px;
    color: #29415f;
}
QLineEdit, QComboBox {
    border: 1px solid #ccd6e2;
    border-radius: 6px;
    padding: 7px 9px;
    background: #ffffff;
    selection-background-color: #cdddf2;
}
QLineEdit:focus, QComboBox:focus {
    border: 1px solid #3d73dd;
}
QComboBox::drop-down {
    border: none;
    width: 30px;
}
QComboBox QAbstractItemView {
    border: 1px solid #cbd6e4;
    border-radius: 6px;
    background: #ffffff;
    selection-background-color: #d8e6f5;
    selection-color: #17243a;
    padding: 4px;
    outline: none;
}
QPushButton {
    background: #315f91;
    color: #ffffff;
    border: 1px solid #315f91;
    border-radius: 6px;
    padding: 7px 14px;
    font-weight: bold;
}
QPushButton:hover {
    background: #274e78;
    border-color: #274e78;
}
QPushButton:pressed {
    background: #1d3d62;
}
QPushButton:disabled {
    background: #dfe6ef;
    color: #94a3b8;
    border-color: #dfe6ef;
}
QPushButton#secundario {
    background: #ffffff;
    color: #315f91;
    border: 1px solid #bdcada;
}
QPushButton#secundario:hover {
    background: #edf3fa;
    border-color: #88a5c2;
}
QPushButton#peligro {
    background: #ffffff;
    color: #a13d3d;
    border: 1px solid #ddbcbc;
}
QPushButton#peligro:hover {
    background: #fff3f3;
    border-color: #c98e8e;
}
QTableWidget {
    border: 1px solid #dde5ee;
    border-radius: 6px;
    gridline-color: #edf1f5;
    background: #ffffff;
    alternate-background-color: #f7f9fc;
    selection-background-color: #d8e6f5;
    selection-color: #17243a;
}
QTableWidget::item {
    padding: 6px 8px;
}
QHeaderView::section {
    background: #edf3f8;
    color: #29415f;
    padding: 8px 6px;
    border: none;
    border-right: 1px solid #d6e6df;
    border-bottom: 1px solid #ccddd6;
    font-weight: bold;
}
QListWidget {
    border: 1px solid #dfe6ef;
    border-radius: 6px;
    background: #ffffff;
    padding: 4px;
    outline: none;
}
QListWidget::item {
    border-radius: 4px;
    padding: 7px;
}
QListWidget::item:selected {
    background: #d8e6f5;
    color: #17243a;
}
QStatusBar {
    color: #64748b;
    background: #f2f5f9;
    border-top: 1px solid #dde5ef;
    padding: 2px 8px;
}
QToolTip {
    background: #17243a;
    color: #ffffff;
    border: 1px solid #29415f;
    border-radius: 4px;
    padding: 6px 8px;
}
QFrame#tarjeta {
    background: #ffffff;
    border: 1px solid #dfe6ef;
    border-top: 3px solid #d7a64a;
    border-radius: 8px;
}
QLabel#numero {
    color: #17243a;
    font-size: 24pt;
    font-weight: bold;
    background: transparent;
}
QLabel#etiqueta {
    color: #718096;
    background: transparent;
    font-size: 9pt;
}
QLabel#seccion {
    font-weight: bold;
    color: #29415f;
}
QScrollBar:vertical {
    border: none;
    background: #f4f7fa;
    width: 10px;
    margin: 0;
}
QScrollBar::handle:vertical {
    background: #c4cfd8;
    border-radius: 5px;
    min-height: 24px;
}
"""


# ----------------------------------------------------------------------
# Funciones auxiliares para mostrar datos
# ----------------------------------------------------------------------

def termina_en_67(texto):
    """True para enteros 67 y decimales como 1.67, 2.670 o 12.67."""
    try:
        numero = float(str(texto).strip().replace(",", "."))
    except (TypeError, ValueError):
        return False
    if numero == 67:
        return True
    entero = str(abs(numero)).lower()
    return ".67" in entero or entero.endswith("67")


def crear_tabla():
    """Crea una tabla de solo lectura."""
    tabla = QTableWidget()
    tabla.setEditTriggers(QAbstractItemView.NoEditTriggers)
    tabla.setAlternatingRowColors(True)
    tabla.setSelectionBehavior(QAbstractItemView.SelectRows)
    tabla.verticalHeader().setVisible(False)
    tabla.verticalHeader().setDefaultSectionSize(34)
    tabla.horizontalHeader().setStretchLastSection(True)
    tabla.horizontalHeader().setFixedHeight(42)
    tabla.horizontalHeader().setSectionsClickable(True)
    tabla.setShowGrid(False)
    tabla.setSortingEnabled(True)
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
    tabla.setHorizontalHeaderLabels([
        ETIQUETAS_CAMPOS.get(str(columna), str(columna))
        for columna in columnas
    ])
    for i, fila in enumerate(filas):
        for j, columna in enumerate(columnas):
            texto = str(fila.get(columna, ""))
            if str(columna) in ("Team", "grupo", "equipo"):
                texto = nombre_pais_visible(texto)
            item = QTableWidgetItem(texto)
            if termina_en_67(texto):
                item.setBackground(QBrush(QColor("#F4B183")))
                item.setForeground(QBrush(QColor("#5C2E10")))
                item.setTextAlignment(Qt.AlignCenter)
                fuente = item.font()
                fuente.setBold(True)
                item.setFont(fuente)
            tabla.setItem(i, j, item)
    tabla.resizeColumnsToContents()


def crear_canvas():
    """Crea un lienzo de Matplotlib para incrustar en la ventana."""
    figura = Figure(figsize=(5, 4), dpi=100, facecolor="#ffffff")
    return FigureCanvasQTAgg(figura)


def crear_tarjeta(valor, texto):
    """Cuadro con un numero grande y una etiqueta debajo."""
    tarjeta = QFrame()
    tarjeta.setObjectName("tarjeta")
    tarjeta.setMinimumHeight(92)
    caja = QVBoxLayout(tarjeta)
    caja.setContentsMargins(10, 8, 10, 8)
    caja.setSpacing(2)
    numero = QLabel(str(valor))
    numero.setObjectName("numero")
    numero.setAlignment(Qt.AlignCenter)
    numero.setWordWrap(True)
    etiqueta = QLabel(texto)
    etiqueta.setObjectName("etiqueta")
    etiqueta.setAlignment(Qt.AlignCenter)
    etiqueta.setWordWrap(True)
    caja.addWidget(numero)
    caja.addWidget(etiqueta)
    return tarjeta


def poner_valor(tarjeta, valor):
    """Cambia el numero grande de una tarjeta."""
    numero = tarjeta.findChild(QLabel, "numero")
    numero.setText(str(valor))
    if termina_en_67(valor):
        numero.setStyleSheet("color: #ffffff; background: #D97706; border-radius: 6px; padding: 4px 10px; font-weight: bold;")
    else:
        numero.setStyleSheet("")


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
        self.resize(1380, 860)
        self.setMinimumSize(980, 680)
        self.construir_interfaz()
        self.statusBar().showMessage(
            "Datos cargados: " + ARCHIVO_DATOS + " (" + str(len(self.registros)) + " registros)")

    # ------------------------------------------------------------------
    # Construccion de la interfaz
    # ------------------------------------------------------------------

    def construir_interfaz(self):
        central = QWidget()
        central.setObjectName("central")
        principal = QHBoxLayout(central)
        principal.setContentsMargins(0, 0, 0, 0)
        principal.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(218)
        barra_lateral = QVBoxLayout(sidebar)
        barra_lateral.setContentsMargins(18, 22, 18, 16)
        barra_lateral.setSpacing(8)

        marca = QLabel("DATALAB")
        marca.setObjectName("sidebarMark")
        nombre = QLabel("Mundiales FIFA")
        nombre.setObjectName("sidebarBrand")
        nombre.setWordWrap(True)
        grupo = QLabel(NOMBRE_GRUPO)
        grupo.setObjectName("sidebarGroup")
        barra_lateral.addWidget(marca)
        barra_lateral.addWidget(nombre)
        barra_lateral.addWidget(grupo)
        barra_lateral.addSpacing(18)

        self.navegacion = QListWidget()
        self.navegacion.setObjectName("navegacion")
        items = [
            "Inicio",
            "Consultas",
            "Comparar equipos",
            "Gráficos",
            "Resumen",
            "Historial",
            "Resultados guardados",
        ]
        self.navegacion.addItems(items)
        self.navegacion.setCurrentRow(0)
        barra_lateral.addWidget(self.navegacion, 1)

        dataset = QLabel(str(len(self.registros)) + " registros\n" + ARCHIVO_DATOS)
        dataset.setObjectName("sidebarGroup")
        dataset.setAlignment(Qt.AlignCenter)
        dataset.setContentsMargins(8, 10, 8, 10)
        barra_lateral.addWidget(dataset)

        contenido = QWidget()
        columna = QVBoxLayout(contenido)
        columna.setContentsMargins(18, 18, 18, 12)
        columna.setSpacing(12)

        cabecera = QFrame()
        cabecera.setObjectName("pageHeader")
        fila_cabecera = QHBoxLayout(cabecera)
        fila_cabecera.setContentsMargins(18, 12, 18, 12)
        textos = QVBoxLayout()
        textos.setSpacing(2)
        self.page_title = QLabel("Inicio")
        self.page_title.setObjectName("pageTitle")
        self.page_subtitle = QLabel("Resumen general y acceso rápido a las herramientas")
        self.page_subtitle.setObjectName("pageSubtitle")
        self.page_subtitle.setWordWrap(True)
        textos.addWidget(self.page_title)
        textos.addWidget(self.page_subtitle)

        estado = QLabel("● Datos cargados")
        estado.setObjectName("estado_dataset")
        estado.setAlignment(Qt.AlignCenter)
        estado.setMinimumHeight(34)
        fila_cabecera.addLayout(textos, 1)
        fila_cabecera.addWidget(estado)
        columna.addWidget(cabecera)

        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.tabBar().hide()
        self.tabs.addTab(self.crear_tab_inicio(), "Inicio")
        self.tabs.addTab(self.crear_tab_consultas(), "Consultas")
        self.tabs.addTab(self.crear_tab_comparar(), "Comparar equipos")
        self.tabs.addTab(self.crear_tab_graficos(), "Gráficos")
        self.tabs.addTab(self.crear_tab_resumen(), "Resumen")
        self.tabs.addTab(self.crear_tab_historial(), "Historial")
        self.tabs.addTab(self.crear_tab_guardados(), "Resultados guardados")
        self.tabs.currentChanged.connect(self.al_cambiar_tab)
        self.navegacion.currentRowChanged.connect(self.tabs.setCurrentIndex)
        columna.addWidget(self.tabs, 1)

        barra = QHBoxLayout()
        btn_guardar = QPushButton("Guardar resultado")
        btn_guardar.setObjectName("secundario")
        btn_guardar.clicked.connect(self.on_guardar)
        btn_copiar = QPushButton("Copiar fila")
        btn_copiar.setObjectName("secundario")
        btn_copiar.setToolTip("Copiar la fila seleccionada de la tabla actual")
        btn_copiar.clicked.connect(self.copiar_fila_actual)
        btn_exportar = QPushButton("Exportar CSV")
        btn_exportar.setObjectName("secundario")
        btn_exportar.clicked.connect(self.on_exportar)
        btn_salir = QPushButton("Salir")
        btn_salir.setObjectName("peligro")
        btn_salir.clicked.connect(self.close)
        barra.addWidget(btn_guardar)
        barra.addWidget(btn_copiar)
        barra.addWidget(btn_exportar)
        barra.addStretch()
        barra.addWidget(btn_salir)
        columna.addLayout(barra)

        principal.addWidget(sidebar)
        principal.addWidget(contenido, 1)
        self.setCentralWidget(central)
        self.configurar_atajos()

    def configurar_atajos(self):
        QShortcut("Ctrl+F", self, activated=lambda: self.activar_busqueda())
        QShortcut("Ctrl+S", self, activated=self.on_guardar)
        QShortcut("Ctrl+E", self, activated=self.on_exportar)
        QShortcut("Esc", self, activated=self.limpiar_busqueda)

    def activar_busqueda(self):
        self.tabs.setCurrentIndex(1)
        self.txt_buscar.setFocus()
        self.txt_buscar.selectAll()

    def limpiar_busqueda(self):
        if hasattr(self, "txt_buscar"):
            self.txt_buscar.clear()

    def copiar_fila_actual(self):
        foco = QApplication.focusWidget()
        if not isinstance(foco, QTableWidget):
            tablas = self.tabs.currentWidget().findChildren(QTableWidget)
            if len(tablas) == 0:
                QMessageBox.information(self, "Copiar fila", "Esta vista no contiene una tabla seleccionable.")
                return
            foco = tablas[0]
        fila = foco.currentRow()
        if fila < 0:
            QMessageBox.information(self, "Copiar fila", "Selecciona una fila en la tabla.")
            return
        valores = []
        for columna in range(foco.columnCount()):
            item = foco.item(fila, columna)
            valores.append(item.text() if item is not None else "")
        QApplication.clipboard().setText("\t".join(valores))
        self.statusBar().showMessage("Fila copiada al portapapeles")

    def crear_tab_inicio(self):
        tab = QWidget()
        principal = QVBoxLayout(tab)
        principal.setContentsMargins(0, 0, 0, 0)
        principal.setSpacing(12)

        resumen = archivos.cargar_resumen()

        metricas = QHBoxLayout()
        datos_metricas = [
            (str(resumen["total"]), "registros"),
            (str(resumen["mundiales"]), "mundiales"),
            (str(resumen["valores_unicos"][self.campo_equipos]), "selecciones"),
            (str(resumen["campos_numericos"]["Year"]["maximo"]), "último mundial"),
        ]
        for indice, (valor, etiqueta) in enumerate(datos_metricas):
            tarjeta = QFrame()
            tarjeta.setObjectName("tarjeta")
            tarjeta.setMinimumHeight(110)
            layout = QVBoxLayout(tarjeta)
            layout.setContentsMargins(16, 14, 16, 14)
            numero = QLabel(valor)
            numero.setObjectName("metricValue")
            texto = QLabel(etiqueta)
            texto.setObjectName("metricLabel")
            texto.setAlignment(Qt.AlignLeft)
            layout.addWidget(numero)
            layout.addWidget(texto)
            layout.addStretch()
            metricas.addWidget(tarjeta)
        principal.addLayout(metricas)

        contenido = QHBoxLayout()
        panel_acciones = QFrame()
        panel_acciones.setObjectName("panel")
        layout_acciones = QVBoxLayout(panel_acciones)
        layout_acciones.setContentsMargins(16, 14, 16, 14)
        titulo_acciones = QLabel("Acciones rápidas")
        titulo_acciones.setObjectName("panelTitle")
        layout_acciones.addWidget(titulo_acciones)

        acciones = [
            ("Buscar en los datos", 1),
            ("Comparar selecciones", 2),
            ("Abrir gráficos", 3),
            ("Ver resumen", 4),
        ]
        for texto, indice in acciones:
            boton = QPushButton(texto)
            boton.setObjectName("secundario")
            boton.clicked.connect(lambda checked=False, i=indice: self.tabs.setCurrentIndex(i))
            layout_acciones.addWidget(boton)
        layout_acciones.addStretch()

        panel_reciente = QFrame()
        panel_reciente.setObjectName("panel")
        layout_reciente = QVBoxLayout(panel_reciente)
        layout_reciente.setContentsMargins(16, 14, 16, 14)
        titulo_reciente = QLabel("Actividad reciente")
        titulo_reciente.setObjectName("panelTitle")
        layout_reciente.addWidget(titulo_reciente)
        self.lista_inicio = QListWidget()
        self.lista_inicio.setObjectName("actividad")
        self.lista_inicio.setMinimumHeight(180)
        layout_reciente.addWidget(self.lista_inicio)

        contenido.addWidget(panel_acciones, 2)
        contenido.addWidget(panel_reciente, 3)
        principal.addLayout(contenido, 1)

        self.actualizar_inicio()
        return tab

    def actualizar_inicio(self):
        if not hasattr(self, "lista_inicio"):
            return
        entradas = archivos.leer_historial()
        self.lista_inicio.clear()
        self.lista_inicio.setEnabled(True)
        if len(entradas) == 0:
            self.lista_inicio.addItem("Sin actividad todavía")
            self.lista_inicio.setEnabled(False)
            return
        for fecha, consulta, cantidad in reversed(entradas[-8:]):
            self.lista_inicio.addItem(fecha + "  •  " + consulta + "  (" + str(cantidad) + ")")

    def crear_tab_consultas(self):
        tab = QWidget()
        principal = QVBoxLayout(tab)
        rejilla = QGridLayout()

        # Buscar
        caja = QGroupBox("Buscar")
        caja.setMinimumHeight(105)
        fila = QHBoxLayout(caja)
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Equipo, año...")
        self.txt_buscar.returnPressed.connect(self.on_buscar)
        btn = QPushButton("Buscar")
        btn.setToolTip("Buscar en todos los campos (Ctrl+F)")
        btn.clicked.connect(self.on_buscar)
        limpiar = QPushButton("Limpiar")
        limpiar.setObjectName("secundario")
        limpiar.setToolTip("Vaciar el término de búsqueda (Esc)")
        limpiar.clicked.connect(self.limpiar_busqueda)
        fila.addWidget(self.txt_buscar)
        fila.addWidget(btn)
        fila.addWidget(limpiar)
        rejilla.addWidget(caja, 0, 0)

        # Estadisticas basicas (de todo el dataset o de un equipo)
        caja = QGroupBox("Estadísticas básicas")
        caja.setMinimumHeight(105)
        fila = QHBoxLayout(caja)
        self.cmb_estadisticas = QComboBox()
        for campo in analisis.campos_numericos(self.registros):
            self.cmb_estadisticas.addItem(ETIQUETAS_CAMPOS.get(campo, campo), campo)
        self.cmb_equipo_stats = QComboBox()
        self.cmb_equipo_stats.setMaxVisibleItems(15)
        self.cmb_equipo_stats.addItem("Todos", "Todos")
        paises = sorted(analisis.valores_unicos(self.registros, self.campo_equipos))
        for pais in paises:
            self.cmb_equipo_stats.addItem(nombre_pais_visible(pais), pais)
        btn = QPushButton("Calcular")
        btn.clicked.connect(self.on_estadisticas)
        fila.addWidget(self.cmb_estadisticas)
        fila.addWidget(self.cmb_equipo_stats)
        fila.addWidget(btn)
        rejilla.addWidget(caja, 0, 1)

        # Filtrar por condicion
        caja = QGroupBox("Filtrar: campo mayor que...")
        caja.setMinimumHeight(105)
        fila = QHBoxLayout(caja)
        self.cmb_filtro = QComboBox()
        for campo in analisis.campos_numericos(self.registros):
            self.cmb_filtro.addItem(ETIQUETAS_CAMPOS.get(campo, campo), campo)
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
        caja.setMinimumHeight(105)
        fila = QHBoxLayout(caja)
        self.cmb_agrupar = QComboBox()
        campos = analisis.campos_texto(self.registros)
        if "Year" in self.registros[0]:
            campos.append("Year")
        for campo in campos:
            self.cmb_agrupar.addItem(ETIQUETAS_CAMPOS.get(campo, campo), campo)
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
        equipos = sorted(analisis.valores_unicos(self.registros, self.campo_equipos))
        self.cmb_equipo_a = QComboBox()
        self.cmb_equipo_b = QComboBox()
        for equipo in equipos:
            self.cmb_equipo_a.addItem(nombre_pais_visible(equipo), equipo)
            self.cmb_equipo_b.addItem(nombre_pais_visible(equipo), equipo)
        if "Colombia" in equipos:
            self.cmb_equipo_a.setCurrentIndex(self.cmb_equipo_a.findData("Colombia"))
        elif "Brazil" in equipos:
            self.cmb_equipo_a.setCurrentIndex(self.cmb_equipo_a.findData("Brazil"))
        if "Mexico" in equipos:
            self.cmb_equipo_b.setCurrentIndex(self.cmb_equipo_b.findData("Mexico"))
        elif "Germany" in equipos:
            self.cmb_equipo_b.setCurrentIndex(self.cmb_equipo_b.findData("Germany"))
        elif len(equipos) > 1:
            self.cmb_equipo_b.setCurrentIndex(1)

        btn_intercambiar = QPushButton("⇄")
        btn_intercambiar.setObjectName("secundario")
        btn_intercambiar.setToolTip("Intercambiar equipos")
        btn_intercambiar.setFixedWidth(44)
        btn_intercambiar.clicked.connect(self.intercambiar_equipos)
        btn = QPushButton("Comparar")
        btn.clicked.connect(self.on_comparar)
        fila.addWidget(self.cmb_equipo_a, 1)
        fila.addWidget(btn_intercambiar)
        fila.addWidget(self.cmb_equipo_b, 1)
        fila.addWidget(btn)
        principal.addLayout(fila)

        self.tabla_comparar = crear_tabla()
        self.tabla_comparar.setMinimumHeight(150)
        principal.addWidget(self.tabla_comparar)

        # Lista para elegir que campo se grafica, justo encima del grafico
        fila = QHBoxLayout()
        etiqueta = QLabel("Graficar por mundial:")
        etiqueta.setObjectName("seccion")
        self.cmb_campo_comparar = QComboBox()
        for campo in analisis.campos_numericos(self.registros):
            if campo not in analisis.CAMPOS_SIN_PROMEDIO:
                self.cmb_campo_comparar.addItem(
                    ETIQUETAS_CAMPOS.get(campo, campo), campo)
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
        self.tabla_podio.setMinimumHeight(150)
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
        self.lista_guardados.setMinimumHeight(120)
        self.lista_guardados.setMaximumHeight(180)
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
        if len(filas) == 0:
            self.statusBar().showMessage("No se encontraron resultados")

    def al_cambiar_tab(self, indice):
        nombre = self.tabs.tabText(indice)
        subtitulos = {
            "Inicio": "Resumen general y acceso rápido a las herramientas",
            "Consultas": "Explora, filtra y analiza el historial mundialista",
            "Comparar equipos": "Compara el rendimiento de dos selecciones",
            "Gráficos": "Visualiza tendencias y resultados históricos",
            "Resumen": "Revisa estadísticas generales y datos por mundial",
            "Historial": "Consulta las operaciones realizadas durante la sesión",
            "Resultados guardados": "Carga y administra resultados exportados",
        }
        self.page_title.setText(nombre)
        self.page_subtitle.setText(subtitulos.get(nombre, ""))
        if indice >= 0:
            self.navegacion.blockSignals(True)
            self.navegacion.setCurrentRow(indice)
            self.navegacion.blockSignals(False)
        if nombre == "Inicio":
            self.actualizar_inicio()
        elif nombre == "Historial":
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
        campo = self.cmb_estadisticas.currentData()
        equipo = self.cmb_equipo_stats.currentData()
        if equipo == "Todos":
            datos = self.registros
        else:
            datos = analisis.filtrar_igual(self.registros, self.campo_equipos, equipo)
        stats = analisis.calcular_estadisticas(datos, campo)

        resultado = {"equipo": equipo}
        resultado.update(stats)
        archivos.registrar_consulta("estadísticas: " + ETIQUETAS_CAMPOS.get(campo, campo) + " (" + equipo + ")", stats["registros"])
        self.mostrar(self.tabla_consultas, archivos.a_filas(resultado),
                     "estadisticas_" + campo + "_" + equipo)

    def on_filtrar(self):
        campo = self.cmb_filtro.currentData()
        limite = archivos.convertir_valor(self.txt_filtro.text())
        if isinstance(limite, str):
            QMessageBox.warning(self, "Filtrar", "Debes escribir un número.")
            return
        resultado = analisis.filtrar_mayor_que(self.registros, campo, limite)
        archivos.registrar_consulta(ETIQUETAS_CAMPOS.get(campo, campo) + " mayor que " + str(limite), len(resultado))
        self.mostrar(self.tabla_consultas, resultado, "filtro_" + campo + "_mayor_" + str(limite))

    def on_agrupar(self):
        campo = self.cmb_agrupar.currentData()
        grupos = analisis.agrupar_por_categoria(self.registros, campo)
        archivos.registrar_consulta("agrupar por " + ETIQUETAS_CAMPOS.get(campo, campo), len(grupos))
        self.mostrar(self.tabla_consultas, grupos, "agrupado_" + campo)

    # ------------------------------------------------------------------
    # Comparar equipos
    # ------------------------------------------------------------------

    def intercambiar_equipos(self):
        indice_a = self.cmb_equipo_a.currentIndex()
        indice_b = self.cmb_equipo_b.currentIndex()
        self.cmb_equipo_a.setCurrentIndex(indice_b)
        self.cmb_equipo_b.setCurrentIndex(indice_a)

    def on_comparar(self):
        equipo_a = self.cmb_equipo_a.currentData()
        equipo_b = self.cmb_equipo_b.currentData()
        if equipo_a.lower() == equipo_b.lower():
            QMessageBox.warning(self, "Comparar", "Selecciona dos equipos diferentes.")
            return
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
                "Uno de los dos equipos no aparece en los datos. "
                "Usa la búsqueda para ver cómo se llama.")

    def redibujar_comparacion(self):
        """Dibuja el grafico de los equipos comparados con el campo elegido."""
        if len(self.equipos_comparados) == 0:
            return
        figura = self.canvas_comparar.figure
        figura.clear()
        visualizacion.dibujar_evolucion(figura, self.df, self.equipos_comparados,
                                        self.cmb_campo_comparar.currentData())
        self.canvas_comparar.draw()

    def on_guardar_grafico_comparar(self):
        if len(self.equipos_comparados) == 0:
            QMessageBox.information(self, "Guardar gráfico", "Primero compara dos equipos.")
            return
        nombre = "comparar_" + self.cmb_campo_comparar.currentData()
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