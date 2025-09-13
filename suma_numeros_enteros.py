#3) Escribe un programa que sume todos los números enteros comprendidos entre dos valores
#dados por el usuario, excluyendo esos dos valores.
# Programa que suma todos los enteros entre dos valores (excluyendo los extremos)

# Pedir valores al usuario
a = int(input("Ingrese el primer valor: "))
b = int(input("Ingrese el segundo valor: "))

# Asegurar que 'a' sea el menor y 'b' el mayor
if a > b:
    a, b = b, a

suma = 0
for i in range(a + 1, b):  # rango que excluye los extremos
    suma += i

print(f"La suma de los números entre {a} y {b}, excluyendo ambos, es: {suma}")
