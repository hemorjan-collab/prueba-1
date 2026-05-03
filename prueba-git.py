x= int(input("Ingrese un numero: "))

def cambio_en_x():
    elevado=x**2
    return elevado
print(cambio_en_x())

while cambio_en_x() == 0:
    print("No puede ingresar el cero, repita el proceso")
    y=int(input("Ingrese otro numero: "))
    def cambio_en_y():
        elevado2=y**2
        return elevado2