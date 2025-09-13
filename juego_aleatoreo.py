#5) Crea un juego en el que el usuario deba adivinar un número aleatorio entre 0 y 9. Al final, el
#programa debe mostrar cuántos intentos fueron necesarios para acertar el número.
# Agrego colores en ANSI para destacar aciertos y pertidas
#\033[31m → rojo
#\033[32m → verde
#\033[33m → amarillo
#\033[0m → reset (vuelve al color normal)

import random

# Generar un número aleatorio entre 0 y 9
numero_secreto = random.randint(0, 9)

intentos = 0
adivinado = False

print("🎲 Adivina el número entre 0 y 9 🎲")

while not adivinado:
    intento = int(input("Ingresa tu número: "))
    intentos += 1  # contar intento

    if intento == numero_secreto:
        adivinado = True
    else:
        print("❌  No es correcto, intenta de nuevo...")

     
print(f"✅ ¡Correcto! El número era {numero_secreto}.")
print(f"Usaste {intentos} intentos para adivinar el número correcto.")
