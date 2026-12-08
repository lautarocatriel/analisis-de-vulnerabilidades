from src.utils import abrir_archivo, convertir_a_numero, convertir_a_booleano, ordenar_mayor_a_menor, calcular_promedio
from src.vulnerabilities import contar_vulnerabilidades,listar_cvss

ARCHIVO_VULN = r"fuente de informacion/vulnerabilities.csv"

def main():
    print("Bienvenido al programa de análisis de vulnerabilidades.")
    info = abrir_archivo(ruta=ARCHIVO_VULN)
    if info is None:
        return
    cantidad_vuln = contar_vulnerabilidades(info)
    print(f"la cantidad de vulnerabilidades es: {cantidad_vuln}")
    convertir_a_numero(info, 'cvss')
    convertir_a_numero(info, 'epss')
    convertir_a_booleano(info, 'kev')
    convertir_a_booleano(info, 'internet_exposed')
    lista_cvss = listar_cvss(info)
    promedio_cvss = calcular_promedio(lista_cvss)
    print(f"el promedio de cvss es: {promedio_cvss}")
    vulnerabilidades_ordenadas_por_mayor_cvss = ordenar_mayor_a_menor(archivo = info, valor_para_ordenar= "cvss")
    print(vulnerabilidades_ordenadas_por_mayor_cvss)


if __name__ == "__main__":
    main()