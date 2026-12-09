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
    def __init__(self, vista, cpu=None):
        self.vista = vista
        self.cpu = cpu if cpu is not None else JugadorCPU()

    def ejecutar(self):
        """Ciclo del menú principal (se repite hasta elegir Salir)."""
        opcion = ""
        while opcion != "3":
            self.vista.mostrar_menu()
            opcion = self.vista.leer_texto("Elige una opción: ").strip()
            if opcion == "1":
                self._jugar()
            elif opcion == "2":
                self.vista.mostrar_reglas(Reglas.VENCE, Reglas.explicacion)
            elif opcion == "3":
                self.vista.despedida()
            else:
                self.vista.mostrar_error("Opción no válida. Escribe 1, 2 o 3.")

    # ------------------------------------------------------------
    # Flujo de una partida (CU03, CU04, CU06)
    # ------------------------------------------------------------
    def _jugar(self):
        nombre = self._pedir_nombre()
        total = self._pedir_rondas()
        otra_vez = True
        while otra_vez:                          # ciclo «jugar otra vez»
            partida = Partida(nombre, total)     # marcador reiniciado en 0 : 0
            while not partida.terminada:         # ciclo de rondas
                self._jugar_ronda(partida)
            self.vista.mostrar_ganador_final(
                partida.nombre, partida.marcador.ganador(), partida.marcador)
            otra_vez = self._preguntar_otra_vez()

    def _jugar_ronda(self, partida):
        jugada = self._pedir_jugada(partida)
        cpu = self.cpu.elegir_jugada()
        resultado = Reglas.resultado(jugada, cpu)    # el Modelo decide
        partida.registrar_ronda(resultado)
        # Texto «Piedra rompe tijera» solo si hubo ganador
        explicacion = None
        if resultado == "jugador":
            explicacion = Reglas.explicacion(jugada)
        elif resultado == "cpu":
            explicacion = Reglas.explicacion(cpu)
        self.vista.mostrar_ronda(partida.nombre, jugada, cpu, resultado,
                                 explicacion, partida.marcador)

    # ------------------------------------------------------------
    # Lecturas con validación: repiten hasta recibir un dato válido
    # ------------------------------------------------------------
    def _pedir_nombre(self):
        while True:
            nombre = self.vista.leer_texto("Nombre del jugador: ").strip()
            if nombre:
                return nombre
            self.vista.mostrar_error("El nombre no puede estar vacío.")

    def _pedir_rondas(self):
        while True:
            n = validar_rondas(self.vista.leer_texto(
                f"Número de rondas (1-{MAX_RONDAS}): "))
            if n is not None:
                return n
            self.vista.mostrar_error(f"Escribe un número entero entre 1 y {MAX_RONDAS}.")

    def _pedir_jugada(self, partida):
        while True:
            jugada = validar_jugada(
                self.vista.pedir_jugada(partida.ronda_actual, partida.total_rondas))
            if jugada is not None:
                return jugada
            # entrada inválida: NO se consume la ronda, se vuelve a preguntar
            self.vista.mostrar_error("Jugada no válida. Usa piedra (p), papel (pa) o tijera (t).")

    def _preguntar_otra_vez(self):
        while True:
            respuesta = self.vista.leer_texto("\n¿Jugar otra vez? (s/n): ").strip().lower()
            if respuesta in ("s", "si", "sí"):
                return True
            if respuesta in ("n", "no"):
                return False
            self.vista.mostrar_error("Responde con s o n.")
