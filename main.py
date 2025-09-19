from clases.avanzadas import Operaciones

def main():
    op = Operaciones()

    while True:
        print("\n--- MENÚ ---")
        print("1. Elevar Potencia")
        print("2. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "2":
            print("👋 Saliendo del programa...")
            break

        if opcion in ["1", "2"]:
            op.leerNumeros()  

            if opcion == "1":
                op.elevarPotencia()

        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    main()