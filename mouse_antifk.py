import pyautogui
import time
import random

# Configuración
TIEMPO_ESPERA = 5  # Segundos entre movimientos
DISTANCIA_MAX = 100  # Qué tan lejos se mueve (píxeles)

print("🟢 Script iniciado. Presiona Ctrl+C en la terminal para detenerlo por completo.")
print("👀 Mueve el mouse tú mismo para pausar el script temporalmente.")

try:
    while True:
        # 1. Obtenemos la posición actual antes de mover
        x_actual, y_actual = pyautogui.position()

        # 2. Calculamos un movimiento aleatorio cercano
        x_random = random.randint(-DISTANCIA_MAX, DISTANCIA_MAX)
        y_random = random.randint(-DISTANCIA_MAX, DISTANCIA_MAX)

        # Nueva posición objetivo
        nuevo_x = x_actual + x_random
        nuevo_y = y_actual + y_random

        # 3. Movemos el mouse (duration hace que se vea suave)
        pyautogui.moveTo(nuevo_x, nuevo_y, duration=0.5)

        # Guardamos dónde dejamos el mouse
        posicion_script = pyautogui.position()

        # 4. Esperamos X segundos
        print(f"💤 Esperando {TIEMPO_ESPERA} segundos...", end="\r")
        time.sleep(TIEMPO_ESPERA)

        # 5. DETECCIÓN DE USUARIO
        # Verificamos si el mouse sigue donde lo dejamos
        posicion_actual_revisada = pyautogui.position()

        if posicion_script != posicion_actual_revisada:
            print("\n✋ ¡Usuario detectado! Pausando script por 10 segundos...")
            # Si tú moviste el mouse, las coordenadas ya no coinciden.
            # El script entra en un bucle de espera hasta que dejes el mouse quieto un rato.
            time.sleep(10)
            print("🟢 Reanudando actividad automática...")

except KeyboardInterrupt:
    print("\n🛑 Script detenido por el usuario.")