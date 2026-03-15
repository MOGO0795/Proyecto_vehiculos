from modelos.vehiculo import Vehiculo


class Automovil(Vehiculo):
    """Clase que representa un automovil de pasajeros"""

    def __init__(self, marca: str, modelo: str, año: int,
                 numero_puertas: int, tipo_transmision: str):

        super().__init__(marca, modelo, año)
        self._numero_puertas = numero_puertas
        self._tipo_transmision = tipo_transmision

    def abrir_maletero(self) -> None:
        """Abre el maletero del automovil"""
        print(f"Abriendo maletero del {self._marca} {self._modelo}")

    def activar_aire_acondicionado(self) -> None:
        """Activa el sistema de aire acondicionado"""
        print("Aire acondicionado activado")

    def encender_luces(self) -> None:
        """Enciende las luces del automovil"""
        print(f"Luces del {self._marca} {self._modelo} encendidas")

    def usar_limpiaparabrisas(self, velocidad: str) -> None:
        velocidades_validas = {"lenta", "media", "rapida"}

        if velocidad in velocidades_validas:
            print(f"Limpiaparabrisas en velocidad {velocidad}")
        else:
            print("Velocidad no valida. Usa: lenta, media o rapida")

    def obtener_informacion(self) -> str:
        """Implementacion del metodo abstracto"""
        info_base = super().obtener_informacion()
        return (f"{info_base} | "
                f"Puertas: {self._numero_puertas} | "
                f"Transmision: {self._tipo_transmision}")
