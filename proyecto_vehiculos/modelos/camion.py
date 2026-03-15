from modelos.vehiculo import Vehiculo


class Camion(Vehiculo):
    """Clase que representa un camion de carga"""

    def __init__(self, marca: str, modelo: str, año: int,
                 capacidad_carga: float, numero_ejes: int):

        super().__init__(marca, modelo, año)
        self._capacidad_carga = capacidad_carga
        self._numero_ejes = numero_ejes
        self._carga_actual = 0.0

    def cargar(self, peso: float) -> bool:
        """
        Intenta cargar [peso] toneladas.
        Retorna True si pudo cargar, False si supera la capacidad.
        """
        if self._carga_actual + peso <= self._capacidad_carga:
            self._carga_actual += peso
            print(f"Cargado {peso} ton. "
                  f"Total: {self._carga_actual}/{self._capacidad_carga} ton")
            return True
        else:
            print(f"No se puede cargar. Supera la capacidad maxima "
                  f"de {self._capacidad_carga} toneladas")
            return False

    def descargar(self) -> None:
        """Descarga completamente el camion"""
        print(f"Descargando {self._carga_actual} toneladas...")
        self._carga_actual = 0.0
        print("Camion descargado completamente")

    def porcentaje_carga(self) -> float:
        """Retorna el porcentaje de carga actual (0.0 a 100.0)"""
        if self._capacidad_carga <= 0:
            return 0.0
        return (self._carga_actual / self._capacidad_carga) * 100.0

    def obtener_informacion(self) -> str:
        """Implementacion del metodo abstracto"""
        return (f"{self._marca} {self._modelo} ({self._año}) | "
                f"Carga: {self._carga_actual}/{self._capacidad_carga} ton | "
                f"Ejes: {self._numero_ejes} | "
                f"Vel: {self._velocidad_actual} km/h")
