# Clase base
class ControlRemoto:
    def __init__(self, dispositivo):
        self.dispositivo = dispositivo

    def encender(self):
        pass


class ControlTV(ControlRemoto):
    def __init__(self):
        super().__init__("Televisor")

    def encender(self):
        return "Televisor encendido"


class ControlAC(ControlRemoto):
    def __init__(self):
        super().__init__("Aire Acondicionado")

    def encender(self):
        return "Aire Acondicionado encendido"


def activar_dispositivo(control):
    print(control.encender())


# Uso
control_tv = ControlTV()
control_ac = ControlAC()

activar_dispositivo(control_tv)
activar_dispositivo(control_ac)