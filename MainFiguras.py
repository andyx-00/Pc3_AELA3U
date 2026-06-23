import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.WHITE)

# AELA
from E2AELA import Rectangulo, Circulo, probar_figura

def main():
    while True:
        print("\nAREA Y PERIMETRO DE FIGURAS GEOMETRICAS")
        print("1 - Rectángulo")
        print("2 - Circulo")
        print("3 - Salir")

        opcion = input("Ingrese una Opcion: ")

        if opcion == "1":
            base = float(input("Ingrese Base: "))
            altura = float(input("Ingrese Altura: "))
            rectangulo = Rectangulo(base, altura)
            probar_figura(rectangulo)

        elif opcion == "2":
            radio = float(input("Ingrese Radio: "))
            circulo = Circulo(radio)
            probar_figura(circulo)

        elif opcion == "3":
            print("Cerrando sistema")
            break

        else:
            print("Opción incorrecta")

if __name__ == "__main__":
    main()









