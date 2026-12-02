# Recursión y combinatoria en Python
# Código extraído del cuaderno de Jupyter.
# Ejecuta este archivo con Python 3.

# ===== Factorial =====
def factorial(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("El número debe ser un entero no negativo.")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

numero = 5
resultado = factorial(numero)
print("Número:", numero)
print("Factorial:", resultado)

# ===== Permutaciones =====
def permutaciones(lista):
    resultado = []
    def dfs(actual, restantes):
        if len(restantes) == 0:
            resultado.append(actual)
            return
        for i in range(len(restantes)):
            siguiente = restantes[i]
            nuevo_resto = restantes[:i] + restantes[i+1:]
            dfs(actual + [siguiente], nuevo_resto)
    dfs([], lista)
    return resultado

elementos = [1, 2, 3]
resultado = permutaciones(elementos)
print("Elementos:", elementos)
print("Permutaciones encontradas:")
for permutacion in resultado:
    print(permutacion)
print("Total de permutaciones:", len(resultado))

# ===== Permutaciones de tamaño 1 y 2 =====
def permutaciones_de_1_y_2(lista):
    resultado = []
    def dfs(actual, restantes):
        if len(actual) in (1, 2):
            resultado.append(actual)
        if len(actual) == 2:
            return
        for i in range(len(restantes)):
            dfs(actual + [restantes[i]], restantes[:i] + restantes[i+1:])
    dfs([], lista)
    return resultado

elementos = [1, 2, 3]
perms = permutaciones_de_1_y_2(elementos)
print("--- PERMUTACIONES (de 1 y 2) ---")
print("Lista:", perms)
print("Total de permutaciones:", len(perms))

# ===== Combinaciones =====
def combinaciones(lista, r):
    if not isinstance(r, int) or isinstance(r, bool):
        raise ValueError("r debe ser un número entero.")
    if r < 0 or r > len(lista):
        raise ValueError("r debe estar entre 0 y la cantidad de elementos.")
    resultado = []
    def dfs(actual, inicio):
        if len(actual) == r:
            resultado.append(actual)
            return
        for i in range(inicio, len(lista)):
            dfs(actual + [lista[i]], i + 1)
    dfs([], 0)
    return resultado

elementos = [1, 2, 3, 4]
cantidad = 2
resultado = combinaciones(elementos, cantidad)
print("Elementos disponibles:", elementos)
print("Cantidad que vamos a elegir:", cantidad)
print("Combinaciones encontradas:")
for combinacion in resultado:
    print(combinacion)
print("Total de combinaciones:", len(resultado))

# ===== Combinaciones con diferentes valores de r =====
def dfs_combinaciones(lista, r):
    resultado = []
    def dfs(actual, inicio):
        if len(actual) == r:
            resultado.append(actual)
            return
        for i in range(inicio, len(lista)):
            dfs(actual + [lista[i]], i + 1)
    dfs([], 0)
    return resultado

elementos = [1, 2, 3]
for r in [1, 2, 3]:
    combs = dfs_combinaciones(elementos, r)
    print(f"Combinaciones de r = {r} (total: {len(combs)}): {combs}")

# ===== Comprobación con fórmulas =====
n = 4
r = 2
lista = [1, 2, 3, 4]
permutaciones_formula = factorial(n)
combinaciones_formula = factorial(n) // (factorial(r) * factorial(n - r))
print("Para n =", n, "y r =", r)
print("Permutaciones de todos los elementos (n!):", permutaciones_formula)
print("Permutaciones generadas:", len(permutaciones(lista)))
print()
print("Combinaciones de n elementos tomados de r en r:", combinaciones_formula)
print("Combinaciones generadas:", len(combinaciones(lista, r)))
