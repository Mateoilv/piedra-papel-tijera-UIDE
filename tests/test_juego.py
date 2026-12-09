import unittest
from src.modelo import Jugada, JugadorCPU, Marcador, Partida
from src.controlador import validar_jugada, validar_rondas, ControladorJuego


class AzarFalso:
    """Generador «falso»: devuelve siempre la misma jugada (pruebas reproducibles)."""
    def __init__(self, jugada):
        self.jugada = jugada

    def choice(self, opciones):
        return self.jugada


class VistaFalsa:
    """Vista de prueba: entrega respuestas guardadas y registra lo que se muestra."""
    def __init__(self, respuestas):
        self.respuestas = list(respuestas)
        self.errores = 0
        self.ganador = None

    def leer_texto(self, mensaje):
        return self.respuestas.pop(0)

    def pedir_jugada(self, ronda, total):
        return self.respuestas.pop(0)

    def mostrar_menu(self): pass
    def mostrar_reglas(self, *a): pass
    def mostrar_mensaje(self, *a): pass
    def despedida(self): pass
    def mostrar_ronda(self, *a): pass
    def mostrar_marcador(self, *a): pass

    def mostrar_error(self, mensaje):
        self.errores += 1

    def mostrar_ganador_final(self, nombre, ganador, marcador):
        self.ganador = ganador


class TestValidador(unittest.TestCase):
    def test_jugadas_y_atajos(self):
        self.assertEqual(validar_jugada("Piedra"), Jugada.PIEDRA)
        self.assertEqual(validar_jugada(" p "), Jugada.PIEDRA)
        self.assertEqual(validar_jugada("PA"), Jugada.PAPEL)
        self.assertEqual(validar_jugada("t"), Jugada.TIJERA)

    def test_jugadas_invalidas(self):
        for texto in ("lapiz", "", "  ", "3", "piedra papel"):
            self.assertIsNone(validar_jugada(texto))

    def test_rondas(self):
        self.assertEqual(validar_rondas("5"), 5)
        for texto in ("0", "-2", "abc", "", "3.5", "100"):
            self.assertIsNone(validar_rondas(texto))


class TestModelo(unittest.TestCase):
    def test_cpu_inyectada(self):
        cpu = JugadorCPU(AzarFalso(Jugada.TIJERA))
        self.assertEqual(cpu.elegir_jugada(), Jugada.TIJERA)

    def test_cpu_real_solo_devuelve_jugadas_validas(self):
        cpu = JugadorCPU()
        for _ in range(200):
            self.assertIn(cpu.elegir_jugada(), list(Jugada))

    def test_marcador_y_ganador(self):
        m = Marcador()
        self.assertEqual(m.ganador(), "empate")
        m.sumar_punto("jugador"); m.sumar_punto("jugador"); m.sumar_punto("cpu"); m.sumar_punto("empate")
        self.assertEqual((m.puntos_jugador, m.puntos_cpu, m.empates), (2, 1, 1))
        self.assertEqual(m.ganador(), "jugador")
        with self.assertRaises(ValueError):
            m.sumar_punto("otro")

    def test_partida_termina_en_n_rondas(self):
        p = Partida("Mateo", 2)
        self.assertFalse(p.terminada)
        p.registrar_ronda("empate")
        p.registrar_ronda("cpu")
        self.assertTrue(p.terminada)


class TestControlador(unittest.TestCase):
    def test_partida_completa_gana_el_jugador(self):
        # CPU siempre saca tijera; el jugador juega piedra (con un error de entrada en medio)
        respuestas = ["1", "Mateo", "x", "2",          # menú, nombre, rondas inválida, rondas = 2
                      "lapiz", "p", "p",               # jugada inválida (no consume ronda), luego 2 válidas
                      "n", "3"]                        # no jugar otra vez, salir
        vista = VistaFalsa(respuestas)
        ControladorJuego(vista, JugadorCPU(AzarFalso(Jugada.TIJERA))).ejecutar()
        self.assertEqual(vista.ganador, "jugador")
        self.assertEqual(vista.errores, 2)   # rondas inválida + jugada inválida


if __name__ == "__main__":
    unittest.main()
