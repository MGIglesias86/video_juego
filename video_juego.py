import random
intentos = 0 
número_secreto = random.randint(1, 50)
while intentos < 5:
    número = int (input("ingrese un número entre 1 y 50: "))
    if número == número_secreto:
        print("¡Felicidades acertaste!")
        break
    elif número < número_secreto:
        print("El número ingresado es menor al número secreto")
    elif número > número_secreto:
        print("El número ingresado es mayor al número secreto")
    intentos += 1
else:
    print(f"Game over, el número secreto es:{número_secreto} ")