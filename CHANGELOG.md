# Registro de cambios

Todos los cambios relevantes de este repositorio se anotan aquí.
El formato sigue la idea de [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y las versiones, [SemVer](https://semver.org/lang/es/).

## [Sin publicar]

### Añadido

- Integración continua con GitHub Actions: tests con pytest y
  comprobación con ruff en Python 3.10, 3.11, 3.12 y 3.13, con badge
  real de estado en el README.
- `CONTRIBUTING.md`, `SECURITY.md` y plantillas de issue y pull request.
- `pyproject.toml` con metadatos del proyecto y configuración de pytest
  y ruff.
- Ejemplo completo ejecutable en `examples/ejemplo_completo.py`.
- Tests del generador de memorias en `test_memoria.py`.

## [0.1.0] - 2026-12-16

### Añadido

- README con problema, solución, arquitectura, stack, demo y próximos
  pasos.
- `radar.py`: dataclasses `Empresa` y `Ayuda`, reglas de encaje
  (`encaja()`) y cálculo de honorarios solo a éxito (`honorarios()`).
- `memoria.py`: borrador de memoria de solicitud con aviso de revisión
  humana obligatoria.
- `test_radar.py`: tests con pytest de las reglas de encaje y de los
  honorarios, incluidos los casos límite.
- Diagrama de arquitectura y `.gitignore` estándar de Python.

Todos los datos del repositorio son ficticios; no contiene datos de
clientes.
