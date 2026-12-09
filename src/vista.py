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

    def pedir_jugada(self, ronda, total):
        return input(f"Ronda {ronda}/{total} - Tu jugada (piedra/papel/tijera): ")

    def mostrar_ronda(self, nombre, jugada, cpu, resultado, explicacion, marcador):
        print(f"\n  Tú: {jugada.value}  |  CPU: {cpu.value}")
        # La Vista solo da formato al texto; quien decide el resultado es el Modelo
        if resultado == "empate":
            print("  >> Empate.")
        elif resultado == "jugador":
            print(f"  >> ¡Ganaste, {nombre}! {explicacion}.")
        else:
            print(f"  >> Gana la CPU. {explicacion}.")
        self.mostrar_marcador(nombre, marcador)

    def mostrar_marcador(self, nombre, marcador):
        print(f"  Marcador -> {nombre}: {marcador.puntos_jugador} | "
              f"CPU: {marcador.puntos_cpu} | Empates: {marcador.empates}")

    def mostrar_ganador_final(self, nombre, ganador, marcador):
        print(f"\n{self.LINEA}\n  FIN DE LA PARTIDA")
        self.mostrar_marcador(nombre, marcador)
        if ganador == "jugador":
            print(f"  ¡Felicidades {nombre}, ganaste la partida!")
        elif ganador == "cpu":
            print("  La CPU gana la partida. ¡Revancha!")
        else:
            print("  La partida terminó en empate.")
        print(self.LINEA)

    def despedida(self):
        print("\n¡Gracias por jugar! Hasta pronto.")
