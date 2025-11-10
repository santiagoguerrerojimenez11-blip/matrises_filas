def pedir_matriz():
    filas = int(input("Ingrese el número de filas: "))
    columnas = int(input("Ingrese el número de columnas: "))
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            valor = float(input(f"Ingrese el valor para la fila {i+1}, columna {j+1}: "))
            fila.append(valor)
        matriz.append(fila)
    return matriz

def contar_numeros(matriz):
    positivos = 0
    negativos = 0
    ceros = 0
    for fila in matriz:
        for valor in fila:
            if valor > 0:
                positivos += 1
            elif valor < 0:
                negativos += 1
            else:
                ceros += 1
    print(f"Positivos: {positivos}, Negativos: {negativos}, Ceros: {ceros}")
    
    if positivos < negativos and positivos < ceros:
        print("La categoría menos frecuente es: Positivos")
    elif negativos < positivos and negativos < ceros:
        print("La categoría menos frecuente es: Negativos")
    elif ceros < positivos and ceros < negativos:
        print("La categoría menos frecuente es: Ceros")
    else:
        print("Hay empate en la categoría menos frecuente.")

def calcular_promedios(matriz):
    positivos = []
    negativos = []
    for fila in matriz:
        for valor in fila:
            if valor > 0:
                positivos.append(valor)
            elif valor < 0:
                negativos.append(valor)

    if len(positivos) >= 2:
        promedio_positivos = sum(positivos) / len(positivos)
        print(f"Promedio de positivos: {promedio_positivos}")
    else:
        print("No hay suficientes positivos para calcular el promedio.")

    if len(negativos) >= 2:
        promedio_negativos = sum(negativos) / len(negativos)
        print(f"Promedio de negativos: {promedio_negativos}")
    else:
        print("No hay suficientes negativos para calcular el promedio.")

def suma_diagonal(matriz):
    filas = len(matriz)
    columnas = len(matriz[0])
    if filas == columnas:
        suma = 0
        for i in range(filas):
            suma += matriz[i][i]
        print(f"Suma de la diagonal principal: {suma}")
    else:
        print("La matriz no es cuadrada.")

def tres_menores(matriz):
    valores = []
    for i, fila in enumerate(matriz):
        for j, valor in enumerate(fila):
            valores.append((valor, i, j))
    valores.sort()
    
    print("Los tres valores más pequeños y sus posiciones:")
    for valor, i, j in valores[:3]:
        print(f"Valor: {valor}, Posición: ({i}, {j})")

def pares_y_porcentaje(matriz):
    pares = 0
    total = 0
    for fila in matriz:
        for valor in fila:
            if int(valor) % 2 == 0:
                pares += 1
            total += 1
    porcentaje = (pares / total) * 100
    print(f"Cantidad de números pares: {pares}")
    print(f"Porcentaje de números pares: {porcentaje:.2f}%")

def transpuesta(matriz):
    filas = len(matriz)
    columnas = len(matriz[0])
    transpuesta = [[0 for _ in range(filas)] for _ in range(columnas)]
    for i in range(filas):
        for j in range(columnas):
            transpuesta[j][i] = matriz[i][j]
    print("Matriz transpuesta:")
    for fila in transpuesta:
        print(fila)

def es_simetrica(matriz):
    if matriz == [[matriz[j][i] for j in range(len(matriz))] for i in range(len(matriz[0]))]:
        print("La matriz es simétrica.")
    else:
        print("La matriz no es simétrica.")

def analisis_completo(matriz):
    print("Análisis de la matriz:")
    contar_numeros(matriz)
    calcular_promedios(matriz)
    suma_diagonal(matriz)
    tres_menores(matriz)
    pares_y_porcentaje(matriz)
    transpuesta(matriz)
    es_simetrica(matriz)

# Función principal para ejecutar el programa
def main():
    matriz = pedir_matriz()
    analisis_completo(matriz)

if __name__ == "__main__":
    main()