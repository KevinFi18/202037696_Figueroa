# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico
# Sensor de nivel ultrasónico Microsonic
# Kevin Figueroa
# Nivel inicial del tanque expresado en porcentaje
nivel = 10

# Variable que permite mantener activo el monitoreo
monitoreo = True

# Contador de ciclos de muestreo
ciclos = 0

# Límite máximo de ciclos para evitar un bucle infinito
max_ciclos = 50


# Ciclo principal de monitoreo del nivel del tanque
while monitoreo and ciclos < max_ciclos:

    # Incrementa el contador al iniciar cada ciclo
    ciclos += 1

    # Muestra el número del ciclo actual en la terminal
    print(f"\n--- Ciclo {ciclos} ---")

    # Verifica si el sensor presenta una lectura de falla
    # cuando el nivel es exactamente 0% o 100%
    if nivel == 0 or nivel == 100:
        print(f"ERROR: Falla de lectura del sensor - Nivel: {nivel}%")
        monitoreo = False

    # Si el nivel es menor al 15%, se activa la bomba
    elif nivel < 15:
        print(f"Control: Bomba encendida - Nivel bajo: {nivel}%")
        nivel += 5

    # Si el nivel está entre 15% y 85%, se mantiene
    # la operación hidráulica normal
    elif nivel >= 15 and nivel <= 85:
        print(f"Control: Operación hidráulica normal - Nivel: {nivel}%")
        nivel += 2

    # Si el nivel supera el 85%, se apaga la bomba
    # para evitar el rebose del tanque
    else:
        print(f"Control: Bomba apagada - Tanque lleno - Nivel: {nivel}%")
        nivel -= 4


# Mensaje final cuando termina el monitoreo
print(f"\nMonitoreo finalizado. Total de ciclos: {ciclos}")