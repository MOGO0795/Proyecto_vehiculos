from modelos.vehiculo import Vehiculo

class Bicicleta(Vehiculo):

    def __init__(self, marca: str, modelo: str, año: int,
                tipo: str, numero_velocidades: int):
            super().__init__(marca, modelo, año)
            self._tipo = tipo
            self._numero_velocidades = numero_velocidades

    def cambiar_velocidad(self, nueva_vel: int) -> None:
       
        if nueva_vel > 0 and nueva_vel <= self._numero_velocidades:
            self._velocidad_actual = nueva_vel
            print(f"Cambiando a velocidad {self._velocidad_actual}")
        else:
            print("Velocidad no válida")

    def tocar_timbre(self) -> None:
        print("Tocando el timbre")

    def obtener_informacion(self) -> str:
        return (f"{self._marca} {self._modelo} ({self._año}) | "
                f"Tipo: {self._tipo} | "
                f"Velocidades: {self._numero_velocidades} | "
                f"Vel: {self._velocidad_actual} km/h")
        
