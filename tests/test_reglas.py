import unittest
from src.modelo import Jugada, Reglas

P, A, T = Jugada.PIEDRA, Jugada.PAPEL, Jugada.TIJERA


class TestReglas(unittest.TestCase):
    # (jugador, cpu, esperado) → los 9 casos de la Tabla 1 del Autónomo 1
    CASOS = [
        (P, P, "empate"), (P, A, "cpu"), (P, T, "jugador"),
        (A, P, "jugador"), (A, A, "empate"), (A, T, "cpu"),
        (T, P, "cpu"), (T, A, "jugador"), (T, T, "empate"),
    ]

    def test_matriz_de_9_casos(self):
        for jugador, cpu, esperado in self.CASOS:
            with self.subTest(jugador=jugador.value, cpu=cpu.value):
                self.assertEqual(Reglas.resultado(jugador, cpu), esperado)

    def test_explicacion(self):
        self.assertEqual(Reglas.explicacion(P), "Piedra rompe tijera")
        self.assertEqual(Reglas.explicacion(T), "Tijera corta papel")
        self.assertEqual(Reglas.explicacion(A), "Papel envuelve piedra")


if __name__ == "__main__":
    unittest.main()
