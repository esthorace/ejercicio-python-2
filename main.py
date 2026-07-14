from banco.gestion import crear_cuenta


cuenta = crear_cuenta()


while True:
    print(f"\nCuenta de {cuenta.titular} | Saldo: ${cuenta.saldo}")
    print("1. Depositar dinero")
    print("2. Retirar dinero")
    print("3. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        monto_str = input("Monto a depositar: ")
        if monto_str.isdigit():
            monto = int(monto_str)
            print(cuenta.depositar(monto))
        else:
            print("Error, no es un entero")

    if opcion == "2":
        monto_str = input("Monto a retirar: ")
        if monto_str.isdigit():
            monto = int(monto_str)
            print(cuenta.retirar(monto))
        else:
            print("Error, no es un entero")

    if opcion == "3":
        break
