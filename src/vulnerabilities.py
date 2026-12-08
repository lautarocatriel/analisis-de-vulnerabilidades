
def contar_vulnerabilidades(archivo):
    contador = 0
    try:
        for vulnerabilidad in archivo:
            contador += 1
        return contador
    except TypeError:  
        print("no se pudo contabilizar las vulnerabilidades")

def listar_cvss(archivo):
    try:
        lista_cvss = []
        for cvss in archivo:
            lista_cvss.append(cvss["cvss"])
        return lista_cvss
    except TypeError:
        print("No se pudo listar los cvss")


