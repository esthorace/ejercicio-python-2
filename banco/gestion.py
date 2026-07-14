from banco.cuentas import CuentaBancaria


def crear_cuenta():
    titular = input("Nombre del titular de la cuenta: ")
    saldo_str = ""
    while not saldo_str.isdigit():
        saldo_str = input("Saldo inicial: ")
    saldo_inicial = int(saldo_str)
    return CuentaBancaria(titular, saldo_inicial)
