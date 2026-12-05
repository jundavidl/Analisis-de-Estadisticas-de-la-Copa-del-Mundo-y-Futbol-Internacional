"""
visualizacion.py - Entrega Final (DataLab Hub)
Librerias externas: Pandas (cargar y preparar los datos) y Matplotlib (graficos).

Las funciones dibujan sobre una Figure que les entrega la interfaz.
Aqui no hay nada de PyQt5: la interfaz solo llama a estas funciones.
"""
import os
import pandas as pd
from matplotlib.ticker import MaxNLocator

import archivos

VERDE = "#1D9E75"
MORADO = "#534AB7"


# ----------------------------------------------------------------------
# Carga con Pandas
# ----------------------------------------------------------------------

def cargar_con_pandas(nombre_archivo):
    """Carga el dataset con Pandas y devuelve un DataFrame."""
    ruta = os.path.join(archivos.CARPETA, nombre_archivo)
    return pd.read_csv(ruta)


def a_registros(df):
    """Convierte el DataFrame en una lista de diccionarios, que es el formato
    que usan las funciones de analisis.py (igual que en la Entrega 2)."""
    return df.to_dict("records")


# ----------------------------------------------------------------------
# Graficos de barras y de linea (los dos paneles de la pestana Graficos)
# ----------------------------------------------------------------------

def _barras(figura, serie, titulo, etiqueta_x):
    """Barras horizontales a partir de una serie de Pandas."""
    eje = figura.add_subplot(111)
    serie = serie.sort_values()             # el mayor queda arriba
    barras = eje.barh(list(serie.index), list(serie.values), color=VERDE)
    eje.bar_label(barras, padding=3)
    eje.set_title(titulo)
    eje.set_xlabel(etiqueta_x)
    eje.set_xlim(0, serie.max() * 1.12)
    figura.tight_layout()


def _lineas(figura, serie, titulo, etiqueta_y):
    """Grafico de linea (por mundial) a partir de una serie de Pandas."""
    eje = figura.add_subplot(111)
    eje.plot(serie.index, serie.values, marker="o", color=MORADO)
    eje.set_title(titulo)
    eje.set_xlabel("Año")
    eje.set_ylabel(etiqueta_y)
    eje.grid(True, alpha=0.3)
    figura.tight_layout()


def barras_top4(figura, df):
    serie = df[df["Position"] <= 4]["Team"].value_counts().head(10)
    _barras(figura, serie, "Selecciones con más top 4 en mundiales", "Veces entre los 4 primeros")


def barras_participaciones(figura, df):
    serie = df["Team"].value_counts().head(10)
    _barras(figura, serie, "Selecciones con más participaciones", "Mundiales jugados")


def barras_goles(figura, df):
    serie = df.groupby("Team")["Goals For"].sum().sort_values(ascending=False).head(10)
    _barras(figura, serie, "Selecciones con más goles a favor", "Goles a favor (total histórico)")


def barras_victorias(figura, df):
    serie = df.groupby("Team")["Win"].sum().sort_values(ascending=False).head(10)
    _barras(figura, serie, "Selecciones con más victorias", "Victorias (total histórico)")


def lineas_goles_por_partido(figura, df):
    por_anio = df.groupby("Year").agg(goles=("Goals For", "sum"),
                                       juegos=("Games Played", "sum"))
    # Cada partido lo juegan dos equipos, por eso se divide entre 2
    serie = por_anio["goles"] / (por_anio["juegos"] / 2)
    _lineas(figura, serie, "Goles por partido en cada mundial", "Goles por partido")


def lineas_equipos_por_mundial(figura, df):
    serie = df.groupby("Year")["Team"].count()
    _lineas(figura, serie, "Equipos participantes en cada mundial", "Equipos")


def lineas_goles_totales(figura, df):
    serie = df.groupby("Year")["Goals For"].sum()
    _lineas(figura, serie, "Goles totales en cada mundial", "Goles")


# Nombre que ve el usuario -> funcion que dibuja
GRAFICOS = {
    "Barras: selecciones con más top 4": barras_top4,
    "Barras: selecciones con más participaciones": barras_participaciones,
    "Barras: selecciones con más goles a favor": barras_goles,
    "Barras: selecciones con más victorias": barras_victorias,
    "Líneas: goles por partido por mundial": lineas_goles_por_partido,
    "Líneas: equipos por mundial": lineas_equipos_por_mundial,
    "Líneas: goles totales por mundial": lineas_goles_totales,
}


def nombres_graficos():
    """Lista con los nombres de los graficos disponibles."""
    return list(GRAFICOS.keys())


def dibujar_grafico(figura, df, nombre):
    """Borra la figura y dibuja el grafico elegido."""
    figura.clear()
    GRAFICOS[nombre](figura, df)


def guardar_figura(figura, ruta):
    """Guarda la figura como imagen (png, pdf o svg segun la extension)."""
    figura.savefig(ruta, dpi=200, bbox_inches="tight", facecolor="white")


# ----------------------------------------------------------------------
# Comparacion de equipos
# ----------------------------------------------------------------------

def dibujar_evolucion(figura, df, equipos, campo="Position"):
    """Grafico de linea: valor de `campo` de uno o varios equipos en cada
    mundial en que participaron. Con Position, 1 (campeon) queda arriba."""
    eje = figura.add_subplot(111)
    for equipo in equipos:
        datos = df[df["Team"].str.lower() == equipo.lower().strip()]
        datos = datos.sort_values("Year")
        if len(datos) > 0:
            eje.plot(datos["Year"], datos[campo], marker="o",
                     label=datos["Team"].iloc[0])
    if campo == "Position":
        eje.set_title("Posición final por mundial")
        eje.set_ylabel("Posición (1 = campeón)")
        eje.invert_yaxis()                  # la mejor posicion arriba
    else:
        eje.set_title(campo + " por mundial")
        eje.set_ylabel(campo)
    eje.set_xlabel("Año")
    eje.yaxis.set_major_locator(MaxNLocator(integer=True))
    eje.grid(True, alpha=0.3)
    if len(eje.get_lines()) > 0:
        eje.legend()
    else:
        eje.text(0.5, 0.5, "Sin datos para esos equipos", ha="center",
                 va="center", transform=eje.transAxes)
    figura.tight_layout()


def dibujar_vacio(figura, mensaje):
    """Figura vacia con un mensaje, para antes de que haya datos que mostrar."""
    eje = figura.add_subplot(111)
    eje.axis("off")
    eje.text(0.5, 0.5, mensaje, ha="center", va="center", color="#6b7280",
             transform=eje.transAxes)


# ----------------------------------------------------------------------
# Datos para la pestana Resumen
# ----------------------------------------------------------------------

def resumen_a_filas(resumen):
    """Convierte la parte numerica del resumen (un diccionario dentro de otro)
    en una lista de filas para mostrarla como tabla."""
    filas = []
    for campo, extremos in resumen["campos_numericos"].items():
        filas.append({"Campo": campo, "Mínimo": extremos["minimo"], "Máximo": extremos["maximo"]})
    return filas


def lista_anios(df):
    """Anios de los mundiales del dataset, del mas reciente al mas antiguo."""
    return sorted([int(a) for a in df["Year"].unique()], reverse=True)


def resumen_mundial(df, anio):
    """Datos de un mundial: cuantos equipos jugaron, goles, goles por partido
    y el podio (los 3 primeros puestos)."""
    mundial = df[df["Year"] == anio].sort_values("Position")
    goles = int(mundial["Goals For"].sum())
    partidos = int(mundial["Games Played"].sum()) // 2
    podio = []
    for _, fila in mundial.head(3).iterrows():
        podio.append({"Puesto": int(fila["Position"]), "Equipo": str(fila["Team"])})
    return {
        "equipos": len(mundial),
        "goles": goles,
        "goles_por_partido": round(goles / partidos, 2),
        "podio": podio,
    }