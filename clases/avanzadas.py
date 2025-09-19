import math

class Operaciones:
    def __init__(self):
        self.num1 = 0
        self.num2 = 0
        self.resultado = 0

    def leerNumerosPotencia(self):
        while True:
            try:
                self.num1 = int(input("\nNúmero base: "))
                break
            except ValueError:
                print("Entrada inválida, intenta de nuevo.")
        
        while True:
            try:
                self.num2 = int(input("Exponente: "))
                break
            except ValueError:
                print("Entrada inválida, intenta de nuevo.")

    def leerNumeroRaiz(self):
        while True:
            try:
                self.num1 = int(input("\nNúmero para calcular la raíz cuadrada: "))
                break
            except ValueError:
                print("Entrada inválida, intenta de nuevo.")

    def elevarPotencia(self):
        self.resultado = self.num1 ** self.num2
        print(f"{self.num1} ^ {self.num2} = {self.resultado}")

    def raiz(self):
        if self.num1 < 0:
            self.resultado = "No se puede calcular la raíz cuadrada de un número negativo."
        else:
            raiz = math.sqrt(self.num1)
            self.resultado = f"La raíz cuadrada de {self.num1} es {raiz}"
        print(self.resultado)