from modelos.automovil import Automovil
from modelos.motocicleta import Motocicleta
from modelos.camion import Camion
from modelos.bicicleta import Bicicleta


def acelerar_todos(vehiculos: list, veces: int = 3) -> None:
    """Acelera todos los vehiculos de la lista la cantidad indicada"""
    for vehiculo in vehiculos:
        for _ in range(veces):
            vehiculo.acelerar()


def frenar_todos(vehiculos: list) -> None:
    """Frena todos los vehiculos hasta detenerlos"""
    for vehiculo in vehiculos:
        while vehiculo._velocidad_actual > 0:
            vehiculo.frenar()


def reporte_flota(vehiculos: list) -> None:
    for vehiculo in vehiculos:
        if isinstance(vehiculo, Camion):
            vehiculo.cargar(5.0)

    acelerar_todos(vehiculos, veces=3)

    print("\nInformacion actualizada de la flota:")
    for i, vehiculo in enumerate(vehiculos, 1):
        print(f"  {i}. {vehiculo.obtener_informacion()}")

    print("\nFrenando toda la flota...")
    frenar_todos(vehiculos)

    print(f"\nVehiculos procesados: {len(vehiculos)}")


def main():
    print("=" * 55)
    print("     SISTEMA DE GESTION DE VEHICULOS")
    print("=" * 55)

    print("\n--- AUTOMOVIL ---")
    auto = Automovil("Toyota", "Corolla", 2023, 4, "Automatica")
    print(auto.obtener_informacion())
    auto.acelerar()
    auto.acelerar()
    auto.activar_aire_acondicionado()
    auto.abrir_maletero()
    auto.encender_luces()
    auto.frenar()
    print(auto.obtener_informacion())

    print("\n--- MOTOCICLETA ---")
    moto = Motocicleta("Yamaha", "YZF-R6", 2022, 600)
    print(moto.obtener_informacion())
    moto.levantar_caballete()
    moto.ponerse_casco()
    moto.acelerar()
    moto.acelerar()
    moto.hacer_caballito()
    print(moto.obtener_informacion())

    print("\n--- CAMION ---")
    camion = Camion("Volvo", "FH16", 2021, 25.0, 3)
    print(camion.obtener_informacion())
    camion.cargar(10.5)
    camion.cargar(8.0)
    camion.cargar(10.0)
    print(f"Porcentaje de carga: {camion.porcentaje_carga():.1f}%")
    print(camion.obtener_informacion())

    print("\n--- BICICLETA ---")
    bici = Bicicleta("Trek", "Marlin", 2023, "Montaña", 21)
    print(bici.obtener_informacion())
    bici.cambiar_velocidad(5)
    bici.tocar_timbre()
    print(bici.obtener_informacion())

    print("\n--- POLIMORFISMO ---")
    flota = [auto, moto, camion, bici]
    reporte_flota(flota)


if __name__ == "__main__":
    main()

