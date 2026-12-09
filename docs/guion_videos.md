# Guiones de video

## Paso 1 – Video explicativo (3 a 5 min)
1. Presentación (20 s): nombre, materia y juego (Piedra, Papel o Tijera).
2. Repositorio (1 min): mostrar GitHub, README, carpeta `docs/diagramas`, historial de commits y la etiqueta `paso-1`. Explicar cómo se creó (New repository → Public → Add README → .gitignore Python).
3. Entorno (30 s): VS Code, `python --version`, `git --version`, `python -m unittest discover`.
4. Diagramas (1 min): flujo y arquitectura; decir qué parte del flujo cubre cada módulo.
5. Código (1 min): `modelo.py` (`Jugada`, `Reglas`) y `controlador.py` (menú con `while` y `if/elif`). Mostrar que `Reglas.resultado` son las dos decisiones del diagrama de flujo.
6. Cierre (20 s): qué falta para el Paso 2.

## Paso 2 – Video explicativo del desarrollo (3 a 5 min)
- Recorrer `modelo.py`, `vista.py` y `controlador.py`.
- Condicionales: `Reglas.resultado`, `Marcador.sumar_punto`, validaciones.
- Bucles: `while` del menú, de validación, de rondas, de jugar otra vez; `for` en `mostrar_reglas`.
- Comentarios y por qué la Vista no decide quién gana.
- Pruebas: ejecutar `python -m unittest discover -v`.
- Commits y etiqueta `paso-2`.

## Paso 2 – Video demostrativo (2 a 3 min), `python main.py`
1. Opción 2: ver reglas.
2. Opción 1: nombre, rondas inválidas (`abc`, `0`) y luego `3`.
3. Jugada inválida (`lapiz`) y luego atajos (`p`, `pa`, `t`).
4. Ver el marcador, el ganador final y responder `s` para jugar otra vez.
5. Responder `n`, escribir una opción inválida en el menú y salir con `3`.
