
from control_tanque.ultrasonico import ejecutar_control_tanque
from sensor_bme680.industrial import consultar_registros


def mostrar_menu():
    """Muestra las opciones principales del sistema."""

    while True:
        print("\n===================================")
        print(" SISTEMA DE MONITOREO INDUSTRIAL")
        print("===================================")
        print("1. Control y monitoreo del tanque")
        print("2. Consulta del sensor BME680")
        print("3. Salir")

        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_control_tanque()

        elif opcion == "2":
            consultar_registros()

        elif opcion == "3":
            print("Sistema finalizado.")
            break

        else:
            print("Opcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    mostrar_menu()
