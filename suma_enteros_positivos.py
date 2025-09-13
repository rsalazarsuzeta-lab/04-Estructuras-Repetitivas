#7) Crea un programa que calcule la suma de todos los números comprendidos entre 0 y un
#número entero positivo indicado por el usuario.

print("Programa de suma de números.")
print("Introduce 0 en cualquier momento para finalizar.")

suma = 0
contador = 0  # Contador de números válidos

while True:
    entrada = input("Ingresa un número entero positivo: ")

    # Primero verificamos si es entero válido
    if entrada.isdigit():  # Solo acepta caracteres numéricos positivos
        num = int(entrada)

        if num == 0:
            print("Se ha elegido finalizar la suma.")
            break

        if num > 0:
            suma += num
            contador += 1
        else:
            print("❌ No se permiten números negativos. Intenta nuevamente.")
            continue

    else:
        # Si no es un dígito puro, verificamos si es un flotante
        try:
            float_valor = float(entrada)
            print("❌ No se permiten números decimales (flotantes). Intenta nuevamente.")
        except ValueError:
            print("❌ Entrada inválida. Ingresa solo enteros positivos o 0 para salir.")
        continue

    # Cada 5 números válidos mostrar suma parcial y preguntar si desea seguir
    if contador == 5:
        print(f"\nHas introducido {contador} números válidos.")
        print(f"La suma parcial es: {suma}")
        opcion = input("¿Quieres continuar ingresando números? (s para sí / 0 para finalizar): ")

        if opcion == "0":
            print("Se ha elegido finalizar la suma.")
            break
        else:
            contador = 0  # Reiniciar contador

# Resultado final
print("\nLa suma total de los números ingresados es:", suma)
