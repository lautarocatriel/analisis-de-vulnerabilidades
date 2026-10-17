import csv

def abrir_archivo(ruta):
    try:
        with open(ruta, "r") as archivo:
            datos = csv.DictReader(archivo)
            return list(datos)
    except FileNotFoundError:
        print(f"Error al abrir el archivo:{FileNotFoundError}")


def contar_vulnerabilidades(archivo):
    contador = 0
    try:
        for vulnerabilidad in archivo:
            contador += 1
        return contador
    except:
        print("no se pudo contabilizar las vulnerabilidades")

def convertir_a_numero(archivo, dato_a_modificar):
    try:
        for dato in archivo:
            dato[dato_a_modificar] = float(dato[dato_a_modificar])
    except:
        print(f"no se pudo convertir a numero el {dato} en {dato_a_modificar}")


def convertir_a_booleano(archivo,dato_a_modificar):
    try:
        for dato in archivo:
            dato[dato_a_modificar] = (dato[dato_a_modificar].lower() == "true")
    except:
        print(f"no se pudo convertir a booleano el {dato} en {dato_a_modificar}")