class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return f"Depósito exitoso. Nuevo saldo: ${self.saldo}"
        return "Monto inválido"

    def retirar(self, monto):
        if monto > 0:
            self.saldo -= monto
            return f"Retiro exitoso. Nuevo saldo: ${self.saldo}"
        return "Monto inválido"
