"""CAPA DE VISTA (consola): solo lee y muestra textos. No contiene reglas."""


class VistaConsola:
    LINEA = "=" * 40

    def leer_texto(self, mensaje):
        return input(mensaje)

    def mostrar_menu(self):
        print(f"\n{self.LINEA}\n  PIEDRA, PAPEL O TIJERA\n{self.LINEA}")
        print("  1. Jugar\n  2. Ver reglas\n  3. Salir")

    def mostrar_reglas(self, vence, explicacion):
        print("\nREGLAS: gana quien vence a la jugada del rival.")
        for ganadora in vence:                # bucle for sobre la tabla de reglas
            print(f"  - {explicacion(ganadora)}.")

    def mostrar_error(self, mensaje):
        print(f"  [!] {mensaje}")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def despedida(self):
        print("\n¡Gracias por jugar! Hasta pronto.")
