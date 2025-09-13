#2) Desarrolla un programa que solicite al usuario un número entero y determine la cantidad de
#dígitos que contiene
# Programa que pide un número entero y cuenta sus dígitos

numero = input("Ingrese un número entero: ")

# Manejo de signo negativo (si existe)
if numero.startswith("-"):
    numero = numero[1:]

cantidad_digitos = len(numero)

print("El número tiene", cantidad_digitos, "dígitos.")
