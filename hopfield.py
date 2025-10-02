x1 = [1, 1, 1, 0]
x2 = [0, 0, 0, 1]

def ceros_a_menos_uno(matriz):
    for i in range(len(matriz)):
        if matriz[i] == 0:
            matriz[i] = -1
    return matriz

x1 = ceros_a_menos_uno(x1)
x2 = ceros_a_menos_uno(x2)

def transpuesta(matriz):
    transpuesta = []
    for i in matriz:
        transpuesta.append([i])
    return transpuesta    

x1t = transpuesta(x1)
x2t = transpuesta(x2)

def producto(xt1, x1):
    resultado = []
    for i in x1:
        fila = []
        for j in xt1:
            fila.append(i * j[0])
        resultado.append(fila)
    return resultado

print(x1t)
print(x1)
print("-----")

p1 = producto(x1t, x1)
p2 = producto(x2t, x2)

def sumatoria(p1, p2):
    resultado = []
    for i in range(len(p1)):
        fila = []
        for j in range(len(p1[i])):
            fila.append(p1[i][j] + p2[i][j])
        resultado.append(fila)
    return resultado

s = sumatoria(p1, p2)

def diagonal(m):
    for i in range(len(m)):
        m[i][i] = 0
    return m

d = diagonal(s)

# for fila in d:
#     print(fila)
 
 #==============================

def buscar(x, y):
    r = []
    for i in range(len(x)):
        s = 0
        for j in range(len(y[i])):
            s += x[j] * y[i][j]
        r.append(s)
    return r

def activacion(r):
    for i in range(len(r)):
        if r[i] > 0:
            r[i] = 1
        else:
            r[i] = -1
    return r

def comprobar (x, y):
    if x == y:
        return True
    else:
        return False
    
# def hopfield(x, peso):
#     while(not comprobar(x, r)):
#         x = r
#         r = buscar(x, peso)
#         r = activacion(r)
#     return r

def hopfield(x, peso):
    r = buscar(x, peso)       
    r = activacion(r)
    iteracion = 1
    print(f"Iteración {iteracion}: {r}")
    
    while not comprobar(x, r):
        x = r.copy()             
        r = buscar(x, peso)
        r = activacion(r)
        iteracion += 1
        print(f"Iteración {iteracion}: {r}")
        
    return r

A = [1,1,1,-1]
print("Entrada: ", A)

res = hopfield(A, d)
print("Resultado final: ", res)
