"""Punto de entrada del juego Piedra, Papel o Tijera."""
from src.vista import VistaConsola
from src.controlador import ControladorJuego


def main():
    try:
        ControladorJuego(VistaConsola()).ejecutar()
    except (KeyboardInterrupt, EOFError):
        # RNF02: el programa nunca debe cerrarse con un error feo
        print("\nJuego interrumpido. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
