"""Tests de radar.py con pytest.

Ejecutar con: pytest
Todos los datos son ficticios.
"""

from dataclasses import replace
from datetime import date

import pytest

from radar import Ayuda, Empresa, encaja, honorarios

# Fecha dentro del plazo de la ayuda de ejemplo.
HOY = date(2027, 1, 15)


@pytest.fixture
def empresa() -> Empresa:
    """Microempresa ficticia que cumple los requisitos de la ayuda."""
    return Empresa(
        nombre="Microempresa de ejemplo",
        sector="comercio",
        empleados=6,
        antiguedad_anios=3,
        provincia="Madrid",
    )


@pytest.fixture
def ayuda() -> Ayuda:
    """Ayuda ficticia de crecimiento de enero."""
    return Ayuda(
        nombre="Ayuda de crecimiento de enero",
        sectores={"comercio", "hostelería", "servicios"},
        antiguedad_minima_anios=1,
        max_empleados=10,
        fecha_apertura=date(2027, 1, 1),
        fecha_cierre=date(2027, 1, 31),
        importe_maximo=20_000,
    )


def test_encaja_cuando_cumple_todo(empresa, ayuda):
    assert encaja(empresa, ayuda, hoy=HOY) is True


def test_no_encaja_con_antiguedad_insuficiente(empresa, ayuda):
    empresa_joven = replace(empresa, antiguedad_anios=0.5)
    assert encaja(empresa_joven, ayuda, hoy=HOY) is False


def test_no_encaja_con_demasiados_empleados(empresa, ayuda):
    empresa_grande = replace(empresa, empleados=25)
    assert encaja(empresa_grande, ayuda, hoy=HOY) is False


def test_no_encaja_con_sector_no_admitido(empresa, ayuda):
    otra_empresa = replace(empresa, sector="minería")
    assert encaja(otra_empresa, ayuda, hoy=HOY) is False


@pytest.mark.parametrize(
    "fecha",
    [date(2026, 12, 15), date(2027, 2, 15)],
    ids=["antes_de_la_apertura", "despues_del_cierre"],
)
def test_no_encaja_con_el_plazo_cerrado(empresa, ayuda, fecha):
    assert encaja(empresa, ayuda, hoy=fecha) is False


def test_honorarios_es_el_diez_por_ciento():
    assert honorarios(20_000) == 2_000
    assert honorarios(12_345.67) == 1_234.57


def test_honorarios_sin_concesion_es_cero():
    # Solo a éxito: si no se concede nada, no se cobra nada.
    assert honorarios(0) == 0


def test_honorarios_rechaza_importes_negativos():
    with pytest.raises(ValueError):
        honorarios(-100)
