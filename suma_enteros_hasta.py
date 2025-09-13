#4) Elabora un programa que permita al usuario ingresar números enteros y los sume en
#secuencia. El programa debe detenerse y mostrar el total acumulado cuando el usuario ingrese un 0.
# Programa que suma números hasta que el usuario ingrese 0

total = 0  # acumulador

while True:
    numero = int(input("Ingresa un número entero (0 para terminar): "))
    
    if numero == 0:
        break  # salir del bucle si el número es 0
    
    total += numero  # acumular la suma

print("La suma total es:", total)
