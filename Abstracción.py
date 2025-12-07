#"Control Remoto"
#"En el control solo vemos botones(encender, subir volumen), pero no necesariamente debemos saber como funciona los circuitos internos."

class ControlRemoto:
    def __init__(self):
        self.__encendido = False

    def encender(self):
        self.__encendido = True
        print("Televisor encendido")

    def apagar(self):
        self.__encendido = False
        print("Televisor apagado")

    def subir_volumen(self):
        if self.__encendido:
            print("Volumen subiendo")
        else:
            print("Primero enciende el televisor")

# Uso
control = ControlRemoto()
control.encender()
control.subir_volumen()
control.apagar()
control.subir_volumen()