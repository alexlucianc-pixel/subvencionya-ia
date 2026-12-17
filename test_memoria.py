"""Tests de memoria.py con pytest.

Ejecutar con: pytest
Todos los datos son ficticios.
"""

from datetime import date

import pytest

from memoria import generar_memoria
from radar import Ayuda, Empresa


@pytest.fixture
def empresa() -> Empresa:
    """Microempresa ficticia de Madrid."""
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


def test_memoria_incluye_aviso_de_revision_humana(empresa, ayuda):
    texto = generar_memoria(empresa, ayuda, inversion=35_000)
    assert "REQUIERE REVISIÓN HUMANA" in texto


def test_memoria_incluye_datos_de_empresa_y_ayuda(empresa, ayuda):
    texto = generar_memoria(empresa, ayuda, inversion=35_000)
    assert "Microempresa de ejemplo" in texto
    assert "Ayuda de crecimiento de enero" in texto
    assert "01/01/2027" in texto
    assert "31/01/2027" in texto


def test_memoria_deja_huecos_por_completar(empresa, ayuda):
    # El borrador nunca debe parecer listo para presentar sin revisión.
    texto = generar_memoria(empresa, ayuda, inversion=35_000)
    assert "[DESCRIBIR EL PROYECTO" in texto
    assert "[COMPLETAR" in texto


@pytest.mark.parametrize("inversion", [0, -1_000])
def test_memoria_rechaza_inversion_no_positiva(empresa, ayuda, inversion):
    with pytest.raises(ValueError):
        generar_memoria(empresa, ayuda, inversion=inversion)
