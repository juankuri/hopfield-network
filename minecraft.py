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

def buscar(vector, matriz):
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

def hopfield(x, peso):
    r = buscar(x, peso)       
    r = activacion(r)
    iteracion = 1
    
    while not son_iguales(x, r):
        x = r.copy()             
        r = buscar(x, peso)
        r = activacion(r)
        iteracion += 1

    print(f"Iteraciones: {iteracion}")        
    return r

# =========================
# PATRONES DE ENTRENAMIENTO
# =========================

wither_face = [
    1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,
    1,1,0,0,1,0,0,1,1,
    1,1,1,1,1,1,1,1,1,
    1,1,1,0,0,0,1,1,1,
    1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,
]


tulip = [
    0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,1,0,1,
    0,0,0,0,0,0,1,1,1,
    0,0,0,0,0,0,1,1,1,
    0,0,0,0,0,0,0,1,0,
    0,0,0,0,0,0,0,0,0,
]

heart = [
    0,1,1,0,0,1,1,0,0,
    1,1,1,1,1,1,1,1,0,
    1,1,1,1,1,1,1,1,0,
    0,1,1,1,1,1,1,0,0,
    0,0,1,1,1,1,0,0,0,
    0,0,0,1,1,0,0,0,0,
    0,0,0,0,0,0,0,0,0
]

wither_face = convertir_ceros_a_menos_uno(wither_face)
tulip = convertir_ceros_a_menos_uno(tulip)
heart = convertir_ceros_a_menos_uno(heart)

# =========================
#        ENTRENAMIENTO
# =========================
heart_t = transpuesta(heart)
heart_patron = producto(heart_t, heart)

wither_t = transpuesta(wither_face)
wither_patron = producto(wither_t, wither_face)

tulip_t = transpuesta(tulip)
tulip_patron = producto(tulip_t, tulip)

pesos_suma = sumatoria(wither_patron, tulip_patron)
pesos_suma = sumatoria(pesos_suma, heart_patron)

pesos = poner_diagonal_cero(pesos_suma)
# =========================
# PRUEBA
# =========================

# entrada = [-1, 1, -1, 1, -1,
#             1, -1, 1, -1, 1,
#             1,  1, -1, 1,  1,
#            -1,  1, -1, 1, -1]


# entrada = wither_face.copy()

entrada = [
    0,0,0,0,1,0,0,0,0,
    0,0,0,1,1,0,0,0,0,
    0,0,0,0,1,0,0,0,0,
    0,0,0,0,1,0,0,0,0,
    0,0,0,0,1,0,0,0,0,
    0,0,0,0,1,0,0,0,0,
    0,0,0,0,1,0,0,0,0
]


# import random
# random1 = random.randint(0, 62)
# random2 = random.randint(0, 62)
# random3 = random.randint(0, 62)
# random4 = random.randint(0, 62)
# random5 = random.randint(0, 62)
# random6 = random.randint(0, 62)
# random7 = random.randint(0, 62)
# random8 = random.randint(0, 62)
# random9 = random.randint(0, 62)
# random10 = random.randint(0, 62)


# entrada[random1] = -entrada[random1] 
# entrada[random2] = -entrada[random2] 
# entrada[random3] = -entrada[random3] 
# entrada[random4] = -entrada[random4]
# entrada[random5] = -entrada[random5]
# entrada[random6] = -entrada[random6]
# entrada[random7] = -entrada[random7]
# entrada[random8] = -entrada[random8]
# entrada[random9] = -entrada[random9]
# entrada[random10] = -entrada[random10]


salida = hopfield(entrada, pesos)


def imprimir_patron(vector, filas, columnas):
    for i in range(filas):
        fila = vector[i*columnas:(i+1)*columnas]
        print("".join("██" if x == 1 else "  " for x in fila))
    print()

print("Entrada:")
imprimir_patron(entrada, 7, 9)

print("Salida:")
imprimir_patron(salida, 7, 9)
