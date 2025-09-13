#9) Elabora un programa que permita al usuario ingresar 100 números enteros y luego calcule la
#media de esos valores. (Nota: puedes probar el programa con una cantidad menor, pero debe
#poder procesar 100 números cambiando solo un valor).

# Calculo la media de N números enteros de 100 números, pero con fines prácticos
# sólo ingreso 10, los cuales se pueden cambiar para evaluar 100

N = 10

numeros = []
print(f"Ingresa {N} números enteros:")

for i in range(N):
    while True:  # bucle para validar que sea entero
        try:
            num = int(input(f"Número {i+1}: "))
            numeros.append(num)
            break
        except ValueError:
            print("Error: Debes ingresar un número entero válido.")

# Calcular la media
suma = sum(numeros)
media = suma / N

print("\n=== RESULTADO ===")
print(f"Suma total: {suma}")
print(f"Media de los {N} números ingresados: {media}")
