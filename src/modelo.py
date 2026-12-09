"""
CAPA DE MODELO (datos y reglas del juego).
No sabe nada de pantallas ni de teclado: solo contiene la lógica.
"""
from enum import Enum


class Jugada(Enum):
    """Las tres jugadas posibles."""
    PIEDRA = "piedra"
    PAPEL = "papel"
    TIJERA = "tijera"


class Reglas:
    """Tabla «quién vence a quién» y la función que decide cada ronda."""

    # Cada clave vence al valor: piedra → tijera, tijera → papel, papel → piedra
    VENCE = {
        Jugada.PIEDRA: Jugada.TIJERA,
        Jugada.TIJERA: Jugada.PAPEL,
        Jugada.PAPEL: Jugada.PIEDRA,
    }
    VERBOS = {
        Jugada.PIEDRA: "rompe",
        Jugada.TIJERA: "corta",
        Jugada.PAPEL: "envuelve",
    }

    @staticmethod
    def resultado(jugador, cpu):
        """Devuelve 'empate', 'jugador' o 'cpu' (9 casos → 2 decisiones)."""
        if jugador == cpu:                    # decisión 1: ¿jugadas iguales?
            return "empate"
        if Reglas.VENCE[jugador] == cpu:      # decisión 2: ¿la mía vence a la CPU?
            return "jugador"
        return "cpu"

    @staticmethod
    def explicacion(ganadora):
        """Texto tipo «Piedra rompe tijera» para la jugada ganadora."""
        perdedora = Reglas.VENCE[ganadora]
        return f"{ganadora.value.capitalize()} {Reglas.VERBOS[ganadora]} {perdedora.value}"
