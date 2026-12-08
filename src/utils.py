import csv

def abrir_archivo(ruta):
    try:
        with open(ruta, "r") as archivo:
            datos = csv.DictReader(archivo)
            return list(datos)
    except FileNotFoundError:
        print(f"Error al abrir el archivo:{ruta}")
        return None


def convertir_a_numero(archivo, dato_a_modificar):
    try:
        for dato in archivo:
            dato[dato_a_modificar] = float(dato[dato_a_modificar])
    except ValueError:  
        print(f"no se pudo convertir a numero el {dato} en {dato_a_modificar}")
    except KeyError:
        print(f"La clave para ordenar {dato_a_modificar} no existe")


def convertir_a_booleano(archivo,dato_a_modificar):
    try:
        for dato in archivo:
            dato[dato_a_modificar] = (dato[dato_a_modificar].lower() == "true")
    except AttributeError: 
        print(f"no se pudo convertir a booleano el {dato} en {dato_a_modificar}")
    except KeyError:
        print(f"La clave para convertir a booleano {dato_a_modificar} no existe")
    


def ordenar_mayor_a_menor(archivo, valor_para_ordenar):
    try:
        return sorted(archivo,reverse=True,key=lambda vuln: vuln[valor_para_ordenar])
    except TypeError:
        print("No se pudo acceder al archivo")
    except KeyError:
        print(f"La clave para ordenar {valor_para_ordenar} no existe")
    

def calcular_promedio(lista):
    try:
        return sum(lista)/len(lista)
    except ZeroDivisionError:
        print("No se puede dividir por cero")
    except TypeError:
        print(f"Tipo de dato incorrecto al intentar calcular el promedio de {lista}")