from clases.avanzadas import Operaciones

def main():
    op = Operaciones()

    while True:
        print("\n--- MENÚ ---")
        print("1. Elevar Potencia")
        print("2. Raíz Cuadrada")
        print("3. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "3":
            print("Saliendo del programa...")
            break

        if opcion == "1":
            op.leerNumerosPotencia()
            op.elevarPotencia()
        elif opcion == "2":
            op.leerNumeroRaiz()
            op.raiz()
        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    main()