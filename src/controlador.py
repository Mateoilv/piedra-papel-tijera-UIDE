"""CAPA DE CONTROL: coordina el flujo entre la Vista y el Modelo."""
from src.modelo import Reglas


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
