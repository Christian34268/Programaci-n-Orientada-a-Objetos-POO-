class ControlRemoto:
    def __init__(self):
        self.__bateria = 100  #Batería privada: nadie puede cambiarla directamente

    def usar(self):
        if self.__bateria > 0:
            self.__bateria -= 10
            print(" Control usado. Batería restante:", self.__bateria, "%")
        else:
            print(" Batería agotada. ¡Cárgalo!")

    def cargar(self):
        self.__bateria = 100
        print(" Control cargado al 100%")

    # Método público para ver la batería (pero no modificarla)
    def ver_bateria(self):
        return self.__bateria

# Uso
control = ControlRemoto()

print("Batería inicial:", control.ver_bateria(), "%")
control.usar()
control.usar()
print("Batería actual:", control.ver_bateria(), "%")
control.cargar()
print("Batería después de cargar:", control.ver_bateria(), "%")

# ❌ Esto NO funciona (y no debería):
# control.__bateria = 200  → Python lo ignora o crea un atributo nuevo, pero no cambia el real