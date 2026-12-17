"""Ejemplo completo de SubvenciónYa con datos ficticios.

Recorre el flujo de principio a fin: define una empresa y una ayuda,
comprueba el encaje con el radar, calcula los honorarios solo a éxito
y genera el borrador de memoria (con revisión humana obligatoria).

Ejecutar desde la raíz del repositorio:

    python examples/ejemplo_completo.py
"""

import sys
from datetime import date
from pathlib import Path

# Permite importar radar.py y memoria.py desde la raíz del repositorio.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from memoria import generar_memoria  # noqa: E402
from radar import Ayuda, Empresa, encaja, honorarios  # noqa: E402


def main() -> None:
    empresa = Empresa(
        nombre="Microempresa de ejemplo",
        sector="comercio",
        empleados=6,
        antiguedad_anios=3,
        provincia="Madrid",
    )
    ayuda = Ayuda(
        nombre="Ayuda de crecimiento de enero",
        sectores={"comercio", "hostelería", "servicios"},
        antiguedad_minima_anios=1,
        max_empleados=10,
        fecha_apertura=date(2027, 1, 1),
        fecha_cierre=date(2027, 1, 31),
        importe_maximo=20_000,
    )

    # Simulamos un día dentro del plazo de solicitud.
    if not encaja(empresa, ayuda, hoy=date(2027, 1, 15)):
        print(f"{empresa.nombre} no encaja en: {ayuda.nombre}")
        return

    print(f"{empresa.nombre} encaja en: {ayuda.nombre}")
    print(f"Honorarios si se concede el máximo: {honorarios(ayuda.importe_maximo):,.2f} €")
    print()
    print(generar_memoria(empresa, ayuda, inversion=35_000))


if __name__ == "__main__":
    main()
