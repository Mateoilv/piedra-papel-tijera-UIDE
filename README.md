# Piedra, Papel o Tijera

Proyecto de **Lógica de Programación** · Universidad Internacional del Ecuador (UIDE) · Ingeniería en Inteligencia Artificial
**Autor:** Mateo Lema · **Docente:** Ing. Vannessa Heredia

Juego de consola en Python: el jugador se enfrenta a la computadora en las rondas que elija.
Implementa el diseño del Aprendizaje Autónomo 1 (casos de uso, diagrama de flujo, secuencia y arquitectura en capas MVC).

## Cómo ejecutar
```bash
git clone https://github.com/Mateoilv/piedra-papel-tijera-UIDE.git
cd piedra-papel-tijera-UIDE
python main.py
```
Requisitos: Python 3.10 o superior (no usa librerías externas).

## Pruebas
```bash
python -m unittest discover -v
```

## Estructura (arquitectura en capas / MVC)
```
piedra-papel-tijera-UIDE/
├── main.py                # punto de entrada
├── src/
│   ├── modelo.py          # MODELO: Jugada, Reglas, JugadorCPU, Marcador, Partida
│   ├── vista.py           # VISTA: VistaConsola (solo lee y muestra)
│   └── controlador.py     # CONTROL: ControladorJuego + validadores
├── tests/                 # pruebas unitarias (unittest)
└── docs/diagramas/        # diagramas de flujo, casos de uso, secuencia y arquitectura
```

## Diagramas
| Diagrama de flujo | Arquitectura en capas |
|---|---|
| ![flujo](docs/diagramas/01_diagrama_de_flujo.png) | ![capas](docs/diagramas/04_arquitectura_capas_mvc.png) |

También: [casos de uso](docs/diagramas/02_casos_de_uso.png) · [secuencia](docs/diagramas/03_secuencia_jugar_ronda.png)

## Requisitos ↔ código
| Requisito | Dónde se implementa |
|---|---|
| RF01 Menú | `VistaConsola.mostrar_menu`, `ControladorJuego.ejecutar` |
| RF02 Reglas | `VistaConsola.mostrar_reglas`, `Reglas.VENCE` |
| RF03 Nombre y rondas | `_pedir_nombre`, `_pedir_rondas`, `validar_rondas` |
| RF04 Validar jugada | `validar_jugada`, `_pedir_jugada` |
| RF05 CPU aleatoria | `JugadorCPU.elegir_jugada` |
| RF06 Resultado de la ronda | `Reglas.resultado` |
| RF07 Marcador | `Marcador`, `VistaConsola.mostrar_marcador` |
| RF08 Ganador final y jugar otra vez | `Marcador.ganador`, `_preguntar_otra_vez` |

## Estructuras aplicadas
- **Condicionales:** `if / elif / else` en `Reglas.resultado`, `Marcador.sumar_punto`, el menú y las validaciones.
- **Repetitivas:** `while` (menú, validación de entradas, rondas, jugar otra vez) y `for` (listado de reglas).

## Versiones (tags)
- `paso-1`: configuración del entorno, diagramas y avance inicial.
- `paso-2`: juego completo con pruebas.
