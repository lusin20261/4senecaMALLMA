print("=======================")
print("    MI CALCULADORA     ")
print("=======================")

while True:
    print("")
    print("¿Que operacion deseas realizar")
    print("1. Sumar")
    print("2. Restar")
    print("3. Salir")
    print("------------------------------")

    if opcion == "1":
        num1 = input("ingresa el primer numero:" )
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:" )
        num2 = int(num2)
        print("el resultado de la suma es:",num1 + num2)

    elif opcion == "2":
        num1 = input("ingresa el numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la resta es:",num1-num2)

    elif opcion == "3":
        print("gracias por usar la calculadora")
        break
    else:
        print("opcion incorecta.intenta nuevamenrte.")

print("===============================")
print("        hasta pronto           ")
print("===============================")
