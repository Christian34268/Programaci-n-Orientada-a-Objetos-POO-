# Clase base
class ControlRemoto:
    def __init__(self, dispositivo):
        self.dispositivo = dispositivo

    def encender(self):
        print(f"{self.dispositivo} encendido")

    def apagar(self):
        print(f"{self.dispositivo} apagado")


class ControlTV(ControlRemoto):
    def __init__(self):
        super().__init__("Televisor")

    def cambiar_canal(self, canal):
        print(f"Canal cambiado a {canal}")


class ControlAC(ControlRemoto):
    def __init__(self):
        super().__init__("Aire Acondicionado")

    def ajustar_temperatura(self, grados):
        print(f"Temperatura ajustada a {grados} grados")


# Uso
control_tv = ControlTV()
control_ac = ControlAC()

control_tv.encender()
control_tv.cambiar_canal(5)
control_tv.apagar()

control_ac.encender()
control_ac.ajustar_temperatura(22)
control_ac.apagar()