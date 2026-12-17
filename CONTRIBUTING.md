# Contribuir a SubvenciónYa

Gracias por tu interés. Este repositorio recoge el núcleo de ejemplo de
SubvenciónYa (radar de encaje y borrador de memoria) con datos ficticios.
No contiene datos de clientes y no debe contenerlos nunca.

## Antes de empezar

- Busca si ya existe un issue sobre lo mismo antes de abrir uno nuevo.
- Para cambios grandes, abre primero un issue y comenta el enfoque.
- No incluyas datos reales de empresas, personas, certificados, claves
  ni credenciales en issues, código, tests o ejemplos. Usa datos ficticios.

## Entorno local

Requiere Python 3.10 o superior. Sin dependencias en tiempo de ejecución:
solo biblioteca estándar.

```bash
git clone https://github.com/alexlucianc-pixel/subvencionya-ia.git
cd subvencionya-ia
python -m pip install pytest ruff
```

## Comprobaciones antes de enviar

```bash
ruff check --select E9,F63,F7,F82 .
python -m pytest -q
python examples/ejemplo_completo.py
```

Las mismas comprobaciones se ejecutan en GitHub Actions en cada push y
pull request contra `main` (Python 3.10, 3.11, 3.12 y 3.13).

## Estilo

- Código y comentarios en español, como el resto del proyecto.
- Funciones pequeñas, con tipos y docstrings que expliquen el porqué.
- Reglas de encaje explícitas y comprobables: cada regla nueva lleva su test.
- Nada de métricas, clientes ni resultados inventados en la documentación.

## Pull requests

1. Crea una rama descriptiva, por ejemplo `fix/plazo-cierre` o
   `feat/regla-provincia`.
2. Haz commits pequeños con mensajes claros en español.
3. Rellena la plantilla del pull request: qué cambia, por qué y cómo se
   ha probado.
4. Espera a que los tests de GitHub Actions pasen antes de pedir revisión.

## Seguridad

Si encuentras un problema de seguridad, no lo publiques en un issue:
sigue las indicaciones de [SECURITY.md](SECURITY.md).
