#Información de caracteristicas y especificacion de nuestra pc

import platform

def infoPc():

    print(f"Sistema operativo: {platform.system()}")
    print(f"arquitectura: {platform.version()}")
    print(f"cpu: {platform.processor()}")
    print(f"maquina: {platform.machine()}")

infoPc()