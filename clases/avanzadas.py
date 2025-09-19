class Operaciones:
    def __init__(self):
        self.num1 = 0
        self.num2 = 0
        self.resultado = 0

    def leerNumeros(self):
        while True:
            try:
                self.num1 = int(input("Número base: "))
                break
            except ValueError:
                print("Entrada inválida, intenta de nuevo.")
        
        while True:
            try:
                self.num2 = int(input("Exponente: "))
                break
            except ValueError:
                print("Entrada inválida, intenta de nuevo.")

    def elevarPotencia(self):
        self.resultado = self.num1 ** self.num2
        print(f"{self.num1} ^ {self.num2} = {self.resultado}")

    def raiz():
        pass