
def ejecutar_control_tanque():
    """Ejecuta la simulación de control del nivel del tanque."""

    # Nivel inicial del tanque en porcentaje.
    nivel = 10

    # Variables de control del monitoreo.
    monitoreo = True
    ciclos = 0
    max_ciclos = 50

    # Ciclo principal de monitoreo.
    while monitoreo and ciclos < max_ciclos:
        ciclos += 1

        print(f"\n--- Ciclo {ciclos} ---")

        # Verifica posibles fallas del sensor.
        if nivel == 0 or nivel == 100:
            print(
                f"ERROR: Falla de lectura del sensor - "
                f"Nivel: {nivel}%"
            )
            monitoreo = False

        # Activa la bomba cuando el nivel es inferior al 15%.
        elif nivel < 15:
            print(
                f"Control: Bomba encendida - "
                f"Nivel bajo: {nivel}%"
            )
            nivel += 5

        # Mantiene la operación hidráulica normal.
        elif 15 <= nivel <= 85:
            print(
                f"Control: Operación hidráulica normal - "
                f"Nivel: {nivel}%"
            )
            nivel += 2

        # Apaga la bomba cuando el nivel supera el 85%.
        else:
            print(
                f"Control: Bomba apagada - "
                f"Tanque lleno - Nivel: {nivel}%"
            )
            nivel -= 4

    print(
        f"\nMonitoreo finalizado. "
        f"Total de ciclos: {ciclos}"
    )


if __name__ == "__main__":
    ejecutar_control_tanque()
