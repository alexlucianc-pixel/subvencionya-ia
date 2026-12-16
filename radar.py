"""Radar de ayudas para pymes de SubvenciónYa.

Código de ejemplo, sin datos reales de clientes: cruza el perfil de una
empresa con los requisitos básicos de una ayuda y calcula los honorarios
solo a éxito.
"""

from dataclasses import dataclass
from datetime import date


@dataclass
class Empresa:
    """Perfil básico de una empresa."""

    nombre: str
    sector: str
    empleados: int
    antiguedad_anios: float
    provincia: str


@dataclass
class Ayuda:
    """Requisitos básicos de una convocatoria de ayuda."""

    nombre: str
    sectores: set[str]
    antiguedad_minima_anios: float
    max_empleados: int
    fecha_apertura: date
    fecha_cierre: date
    importe_maximo: float


def encaja(empresa: Empresa, ayuda: Ayuda, hoy: date | None = None) -> bool:
    """Comprueba si una empresa encaja en una ayuda.

    Revisa la antigüedad mínima, el máximo de empleados, el sector y
    que el plazo de solicitud esté abierto. El parámetro ``hoy`` permite
    simular una fecha concreta en los ejemplos y las pruebas.
    """
    hoy = hoy or date.today()

    # Antigüedad mínima exigida por la convocatoria.
    if empresa.antiguedad_anios < ayuda.antiguedad_minima_anios:
        return False

    # Tamaño máximo de empresa admitido.
    if empresa.empleados > ayuda.max_empleados:
        return False

    # El sector de la empresa debe estar entre los sectores admitidos.
    sectores = {sector.strip().lower() for sector in ayuda.sectores}
    if empresa.sector.strip().lower() not in sectores:
        return False

    # El plazo debe estar abierto: ni antes de la apertura ni tras el cierre.
    if not ayuda.fecha_apertura <= hoy <= ayuda.fecha_cierre:
        return False

    return True


def honorarios(importe_concedido: float) -> float:
    """Devuelve los honorarios: el 10 % del importe concedido, solo a éxito."""
    if importe_concedido < 0:
        raise ValueError("El importe concedido no puede ser negativo")
    return round(importe_concedido * 0.10, 2)


if __name__ == "__main__":
    # Ejemplo ficticio: una microempresa de Madrid.
    empresa = Empresa(
        nombre="Microempresa de ejemplo",
        sector="comercio",
        empleados=6,
        antiguedad_anios=3,
        provincia="Madrid",
    )

    # Ejemplo ficticio: la ayuda de crecimiento de enero.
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
    if encaja(empresa, ayuda, hoy=date(2027, 1, 15)):
        print(f"{empresa.nombre} encaja en: {ayuda.nombre}")
        print(f"Honorarios si se concede el máximo: {honorarios(ayuda.importe_maximo):,.2f} €")
    else:
        print(f"{empresa.nombre} no encaja en: {ayuda.nombre}")
