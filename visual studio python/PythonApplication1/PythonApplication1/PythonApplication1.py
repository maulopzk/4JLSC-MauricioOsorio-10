from math import pi
from multiprocessing import Value

class FiguraGeometrica: #clase padre

    def __init__(self):
        pass
    def descripcion(self):
        return "soy una figura geometrica"

    def area(self):
        return 0



class Cuadrilatero(FiguraGeometrica):
    def __init__(self,base,altura):
        self.base = base
        self.altura = altura



    def descripcion(self):
        return "Cuadrilatero"
    
    def area(self):
        return (self.base * self.altura)/2


class Circulo(FiguraGeometrica):

    def __init__(self,radio):
        self.radio = radio

    def descripcion(self):
        return "Circulo"
    
    def area(self):
        return (pi * (self.radio ** 2))

class Triangulo(FiguraGeometrica):

    def __init__(self,base,altura):
        self.base = base
        self.altura = altura

    def descirpcion(self):
        return "Triangulo"

    def area(self):
        return (self.base * self.altura)/2



#funcion que pide base - altura
def base_altura():

    base = float(input("Ingrese la base de la figura: "))
    altura = float(input("Ingrese la altura de la figura: "))
    return base,altura

#funcion main
def main():

    print("=== Seleccion de una figura geometrica =====")
    bandera = True
    while bandera:
        try:
            opciones = int(input("1) Cuadrilatero\n2) Triangulo\n3) Circulo\n4) Salir\n Ingrese una opcion: "))
            break
        except ValueError:
            print("Tipo de dato no valido, se espera un dato de tipo entero")

    
    match opciones:
        case 1:
            try:
                b,a = base_altura()
                figura = Cuadrilatero(b,a)

            except ValueError:
                print("Error en el ingreso de datos")
        case 2:
            try:
                b,a = base_altura()
                figura = Triangulo(b,a)
            except ValueError:
                print("Error en el ingreso de datos")


        case 3:
            try:
                radio = float(input("Ingresa el radio: "))
                figura = Circulo(radio)
            except:
                print("Se esperan valores numericos de tipo float")

        case 4:
            return 0

    print(f"=== Tipo de figura: {figura.descripcion()}")
    print(f"El area de la figura es: {figura.area():.2f}")


if __name__ == "__main__":
    main()

