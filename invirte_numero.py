# Invertir número con operaciones matemáticas
num = int(input("Ingresa un número: "))
invertido = 0

while num > 0:
    digito = num % 10
    invertido = invertido * 10 + digito
    num //= 10

print("El número invertido es:", invertido)
