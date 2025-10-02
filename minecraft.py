def bipolar(vector):
    return [-1 if x == 0 else 1 for x in vector]

def aplanar_matriz(matriz):
    return [elem for fila in matriz for elem in fila]

def transpuesta(vector):
    return [[i] for i in vector]

def producto(vector_t, vector):
    resultado = []
    for i in vector:
        fila = [i * j[0] for j in vector_t]
        resultado.append(fila)
    return resultado

def sumatoria(m1, m2):
    return [[m1[i][j] + m2[i][j] for j in range(len(m1[i]))] for i in range(len(m1))]

def poner_diagonal_cero(matriz):
    for i in range(len(matriz)):
        matriz[i][i] = 0
    return matriz

# =========================
# HOPFIELD
# =========================

def buscar(vector, matriz):
    resultado = []
    for i in range(len(matriz)):
        s = sum(vector[j] * matriz[i][j] for j in range(len(matriz[i])))
        resultado.append(s)
    return resultado

def activacion(vector_entrada, vector_salida):

    resultado = []
    for i in range(len(vector_salida)):
        if vector_salida[i] > 0:
            resultado.append(1)
        elif vector_salida[i] < 0:
            resultado.append(-1)
        else:
            resultado.append(vector_entrada[i])
    return resultado

def son_iguales(v1, v2):
    return v1 == v2

def hopfield(x, peso, max_iter=100):
    x_actual = x.copy()
    r = buscar(x_actual, peso)
    r = activacion(x_actual, r)
    iteracion = 1
    
    while not son_iguales(x_actual, r) and iteracion < max_iter:
        x_actual = r.copy()
        r = buscar(x_actual, peso)
        r = activacion(x_actual, r)
        iteracion += 1
    
    if iteracion >= max_iter:
        print(f"No convergió después de {max_iter} iteraciones")
    else:
        print(f"Convergió en {iteracion} iteraciones")
    
    return r

def verificar_patron(salida, patrones_dict):
    for nombre, patron in patrones_dict.items():
        if salida == patron:
            return f"Patrón: {nombre}"
        
        patron_invertido = [-x for x in patron]
        if salida == patron_invertido:
            return f"Patrón INVERTIDO: -{nombre}"
    
    return "No es ningún patrón almacenado"

def leer_patron_desde_archivo(nombre_archivo):
    with open(f"dataset/{nombre_archivo}", 'r') as archivo:
        lineas = archivo.readlines()
        patron = []
        for linea in lineas:
            fila = [int(x) for x in linea.strip().split()]
            patron.append(fila)
        return patron

# =========================
# PATRONES
# =========================

wither_face = leer_patron_desde_archivo("wither_face.txt")
tulip = leer_patron_desde_archivo("tulip.txt")
heart = leer_patron_desde_archivo("heart.txt")

# =========================
# ENTRENAMIENTO
# =========================

wither_face = bipolar(aplanar_matriz(wither_face))
tulip = bipolar(aplanar_matriz(tulip))
heart = bipolar(aplanar_matriz(heart))

wither_patron = producto(transpuesta(wither_face), wither_face)
heart_patron = producto(transpuesta(heart), heart)
tulip_patron = producto(transpuesta(tulip), tulip)

pesos_suma = sumatoria(wither_patron, tulip_patron)
pesos_suma = sumatoria(pesos_suma, heart_patron)

pesos = poner_diagonal_cero(pesos_suma)

# =========================
# EJECUCIÓN
# =========================

entrada = leer_patron_desde_archivo("x.txt")
entrada = bipolar(aplanar_matriz(entrada))

def imprimir_patron(vector, filas, columnas):
    for i in range(filas):
        fila = vector[i*columnas:(i+1)*columnas]
        print("".join("██" if x == 1 else "  " for x in fila))
    print()


print("=== ENTRADA ===")
imprimir_patron(entrada, 7, 9)

salida = hopfield(entrada, pesos)

print("\n=== SALIDA ===")
imprimir_patron(salida, 7, 9)

patrones = {
    "wither_face": wither_face,
    "tulip": tulip,
    "heart": heart
}

print("=== VERIFICACIÓN ===")
resultado = verificar_patron(salida, patrones)
print(resultado)
