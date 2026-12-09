"""
CAPA DE MODELO (datos y reglas del juego).
No sabe nada de pantallas ni de teclado: solo contiene la lógica.
"""
import random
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


class JugadorCPU:
    """La computadora: elige una jugada al azar (1/3 de probabilidad cada una)."""

    def __init__(self, azar=None):
        # Se puede inyectar otro generador (útil para pruebas o para una CPU con IA)
        self._azar = azar if azar is not None else random

    def elegir_jugada(self):
        return self._azar.choice(list(Jugada))


class Marcador:
    """Acumuladores de la partida: puntos del jugador, de la CPU y empates."""

    def __init__(self):
        self.puntos_jugador = 0
        self.puntos_cpu = 0
        self.empates = 0

    def sumar_punto(self, resultado):
        if resultado == "jugador":
            self.puntos_jugador += 1
        elif resultado == "cpu":
            self.puntos_cpu += 1
        elif resultado == "empate":
            self.empates += 1
        else:
            raise ValueError(f"Resultado desconocido: {resultado}")

    def ganador(self):
        """Compara los puntos y devuelve 'jugador', 'cpu' o 'empate'."""
        if self.puntos_jugador > self.puntos_cpu:
            return "jugador"
        if self.puntos_cpu > self.puntos_jugador:
            return "cpu"
        return "empate"


class Partida:
    """Datos de una partida: jugador, número de rondas, ronda actual y marcador."""

    def __init__(self, nombre, total_rondas):
        self.nombre = nombre
        self.total_rondas = total_rondas
        self.ronda_actual = 1                # contador de rondas
        self.marcador = Marcador()

    @property
    def terminada(self):
        return self.ronda_actual > self.total_rondas

    def registrar_ronda(self, resultado):
        """Suma el punto del resultado y avanza a la siguiente ronda."""
        self.marcador.sumar_punto(resultado)
        self.ronda_actual += 1
