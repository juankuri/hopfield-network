# =========================
# ENTRENAMIENTO
# =========================

def convertir_ceros_a_menos_uno(vector):
    for i in range(len(vector)):
        if vector[i] == 0:
            vector[i] = -1
    return vector

def transpuesta(vector):
    t = []
    for i in vector:
        t.append([i])
    return t    

def producto(vector_t, vector):
    resultado = []
    for i in vector:
        fila = []
        for j in vector_t:
            fila.append(i * j[0])
        resultado.append(fila)
    return resultado

def sumatoria(m1, m2):
    resultado = []
    for i in range(len(m1)):
        fila = []
        for j in range(len(m1[i])):
            fila.append(m1[i][j] + m2[i][j])
        fila
        resultado.append(fila)
    return resultado

def poner_diagonal_cero(matriz):
    for i in range(len(matriz)):
        matriz[i][i] = 0
    return matriz

# =========================
# HOPFIELD
# =========================

def encontrar(vector, matriz):
    resultado = []
    for i in range(len(matriz)):
        s = 0
        for j in range(len(matriz[i])):
            s += vector[j] * matriz[i][j]
        resultado.append(s)
    return resultado

def activacion(vector):
    for i in range(len(vector)):
        if vector[i] > 0:
            vector[i] = 1
        else:
            vector[i] = -1
    return vector

def son_iguales(v1, v2):
    return v1 == v2

def hopfield(vector, pesos):
    r = encontrar(vector, pesos)
    r = activacion(r)
    while not son_iguales(vector, r):
        vector = r
        r = encontrar(vector, pesos)
        r = activacion(r)
    return r

# =========================
# PATRONES DE ENTRENAMIENTO
# =========================

wither_rose = [0, 1, 1, 1, 0,
               1, 1, 1, 1, 1,
               1, 1, 1, 1, 1,
               0, 1, 1, 1, 0]

tulip       = [0, 1, 0, 1, 0,
               0, 1, 1, 1, 0,
               0, 1, 1, 1, 0,
               0, 0, 1, 0, 0]

wither_rose = convertir_ceros_a_menos_uno(wither_rose)
tulip = convertir_ceros_a_menos_uno(tulip)

# =========================
#        ENTRENAMIENTO
# =========================
wither_rose = convertir_ceros_a_menos_uno(wither_rose)
tulip = convertir_ceros_a_menos_uno(tulip)

wither_t = transpuesta(wither_rose)
wither_patron = producto(wither_t, wither_rose)

tulip_t = transpuesta(tulip)
tulip_patron = producto(tulip_t, tulip)

pesos_suma = sumatoria(wither_patron, tulip_patron)

pesos = poner_diagonal_cero(pesos_suma)
# =========================
# PRUEBA
# =========================

# entrada = [-1, 1, -1, 1, -1,
#             1, -1, 1, -1, 1,
#             1,  1, -1, 1,  1,
#            -1,  1, -1, 1, -1]


entrada       = [0, 0, 0, 0, 0,
               0, 1, 1, 1, 0,
               0, 1, 1, 1, 0,
               0, 0, 0, 0, 0]

salida = hopfield(entrada, pesos)


def imprimir_patron(vector, filas, columnas):
    for i in range(filas):
        fila = vector[i*columnas:(i+1)*columnas]
        print("".join("██" if x == 1 else "  " for x in fila))
    print()

print("Entrada:")
imprimir_patron(entrada, 4, 5)

print("Salida:")
imprimir_patron(salida, 4, 5)

