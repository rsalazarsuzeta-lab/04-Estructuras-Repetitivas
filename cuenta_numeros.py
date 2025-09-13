# 8) Escribe un programa que permita al usuario ingresar 100 números enteros. Luego, el
#programa debe indicar cuántos de estos números son pares, cuántos son impares, cuántos son
#negativos y cuántos son positivos. (Nota: para probar el programa puedes usar una cantidad
#menor, pero debe estar preparado para procesar 100 números con un solo cambio).

# Con fines prácticos con sólo cambiar la cantidad se puede evaluar 100 números 
# pares, impares, positivos y negativos

CANTIDAD = 10  # cambiar a un número menor para probar más rápido

pares = 0
impares = 0
positivos = 0
negativos = 0

for i in range(CANTIDAD):
    num = int(input(f"Ingrese el número {i+1}: "))

    # Contar pares e impares
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

    # Contar positivos y negativos (excluyendo el cero de ambos)
    if num > 0:
        positivos += 1
    elif num < 0:
        negativos += 1

# Mostrar resultados
print("\n--- Resultados ---")
print(f"Números pares: {pares}")
print(f"Números impares: {impares}")
print(f"Números positivos: {positivos}")
print(f"Números negativos: {negativos}")
