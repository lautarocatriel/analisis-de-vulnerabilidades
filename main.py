from utils import abrir_archivo, contar_vulnerabilidades, convertir_a_numero, convertir_a_booleano 


ARCHIVO_VULN = r"fuente de informacion/vulnerabilities.csv"

def __main__():
    print("Bienvenido al programa de análisis de vulnerabilidades.")
    info = abrir_archivo(ruta=ARCHIVO_VULN)
    print(info)
    cantidad_vuln = contar_vulnerabilidades(info)
    print(cantidad_vuln)
    convertir_a_numero(info, 'cvss')
    convertir_a_numero(info, 'epss')
    convertir_a_booleano(info, 'kev')
    convertir_a_booleano(info, 'internet_exposed')
    print(info)



if __name__ == "__main__":
    __main__()