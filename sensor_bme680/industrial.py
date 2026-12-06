
# ESCENARIO 1: Sensor de Calidad de Aire Industrial BME680
# Script de consulta segura mediante diccionarios anidados.

# Diccionario principal con los registros del sensor.
MAPA_BME680 = {
    "0x60": {
        "nombre": "Configuracion de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "nombre": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "nombre": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Numero maximo de consultas permitidas.
MAX_CONSULTAS = 10


def construir_indice_nombres():
    """Construye un indice auxiliar para buscar registros por nombre."""
    return {
        datos.get("nombre", "").casefold(): direccion
        for direccion, datos in MAPA_BME680.items()
    }


def consultar_registros():
    """Permite consultar los registros del sensor BME680."""

    nombres_registros = construir_indice_nombres()

    # Encabezado del programa.
    print("=" * 45)
    print(" CONSULTA SEGURA DEL SENSOR BME680")
    print("=" * 45)
    print("Registros disponibles: 0x60, 0x61 y 0x62")
    print("Puede consultar por direccion o por nombre.")
    print(f"Maximo de consultas: {MAX_CONSULTAS}")

    # Inicializa el contador de consultas.
    contador = 0

    # Limita el numero de intentos de consulta.
    while contador < MAX_CONSULTAS:

        # Solicita una direccion o nombre.
        entrada = input(
            "\nIngrese direccion o nombre (o 'salir'): "
        ).strip()

        # Permite finalizar el programa manualmente.
        if entrada.casefold() == "salir":
            print("Consulta finalizada por el usuario.")
            break

        # Cuenta cada intento realizado.
        contador += 1

        # Normaliza la entrada para buscar por nombre.
        nombre_busqueda = entrada.casefold()

        # Normaliza la direccion hexadecimal a minusculas.
        direccion = entrada.lower()

        # Si no existe la direccion, busca por nombre.
        if direccion not in MAPA_BME680:
            direccion = nombres_registros.get(nombre_busqueda)

        # Recupera el registro de forma segura con .get().
        registro = MAPA_BME680.get(direccion, {})

        # Informa si el registro no existe.
        if not registro:
            print("Error: registro no encontrado.")
            print("Verifique la direccion o el nombre ingresado.")
            print(
                f"Consultas restantes: "
                f"{MAX_CONSULTAS - contador}"
            )
            continue

        # Presenta los datos del registro encontrado.
        print("\n--- ESPECIFICACIONES DEL REGISTRO ---")
        print(f"Direccion: {direccion}")
        print(
            f"Nombre: {registro.get('nombre', 'No disponible')}"
        )
        print(
            f"Estado: {registro.get('status', 'No disponible')}"
        )
        print(
            f"Calibracion: "
            f"{registro.get('calib_val', 'No disponible')}"
        )
        print(
            f"Limite operativo: "
            f"{registro.get('limit', 'No disponible')}"
        )

        # Informa cuantos intentos quedan disponibles.
        print(
            f"\nConsultas restantes: "
            f"{MAX_CONSULTAS - contador}"
        )

    # Informa si se alcanzo el limite de consultas.
    if contador >= MAX_CONSULTAS:
        print("\nSe alcanzo el limite de consultas permitido.")

    # Finaliza el programa.
    print("Programa terminado.")


if __name__ == "__main__":
    consultar_registros()
