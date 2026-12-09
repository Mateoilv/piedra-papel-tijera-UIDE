"""CAPA DE CONTROL: coordina el flujo entre la Vista y el Modelo."""
from src.modelo import Jugada, Reglas, JugadorCPU, Partida

MAX_RONDAS = 99

# Atajos aceptados (RNF01). Se compara siempre en minúsculas.
ATAJOS = {
    "piedra": Jugada.PIEDRA, "p": Jugada.PIEDRA,
    "papel": Jugada.PAPEL, "pa": Jugada.PAPEL,
    "tijera": Jugada.TIJERA, "t": Jugada.TIJERA,
}


def validar_jugada(texto):
    """Validador de entrada: devuelve una Jugada o None si no es válida (RF04)."""
    return ATAJOS.get(texto.strip().lower())


def validar_rondas(texto):
    """Devuelve el número de rondas (entero entre 1 y 99) o None si no es válido."""
    try:
        n = int(texto.strip())
    except ValueError:                    # el texto no era un número
        return None
    if 1 <= n <= MAX_RONDAS:
        return n
    return None


class ControladorJuego:
    def __init__(self, vista):
        self.vista = vista

    def ejecutar(self):
        """Ciclo del menú principal (se repite hasta elegir Salir)."""
        opcion = ""
        while opcion != "3":
            self.vista.mostrar_menu()
            opcion = self.vista.leer_texto("Elige una opción: ").strip()
            if opcion == "1":
                self.vista.mostrar_mensaje("  (El modo de juego se implementa en el Paso 2)")
            elif opcion == "2":
                self.vista.mostrar_reglas(Reglas.VENCE, Reglas.explicacion)
            elif opcion == "3":
                self.vista.despedida()
            else:
                self.vista.mostrar_error("Opción no válida. Escribe 1, 2 o 3.")
