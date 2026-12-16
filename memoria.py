"""Generación del borrador de memoria de solicitud de SubvenciónYa.

Plantilla de ejemplo, sin datos reales de clientes. El texto generado es
un borrador: requiere revisión humana antes de presentarlo.
"""

from datetime import date

from radar import Ayuda, Empresa


def generar_memoria(empresa: Empresa, ayuda: Ayuda, inversion: float) -> str:
    """Genera el borrador de memoria de solicitud.

    A partir de la empresa, la ayuda y la inversión prevista, devuelve
    un texto en español listo para revisar, completar y firmar.
    """
    if inversion <= 0:
        raise ValueError("La inversión prevista debe ser mayor que cero")

    return f"""BORRADOR DE MEMORIA DE SOLICITUD
⚠️ REQUIERE REVISIÓN HUMANA: este texto es un borrador generado
   automáticamente y debe revisarse y completarse antes de presentarlo.

1. Datos de la empresa solicitante
   - Nombre: {empresa.nombre}
   - Sector: {empresa.sector}
   - Provincia: {empresa.provincia}
   - Empleados: {empresa.empleados}
   - Antigüedad: {empresa.antiguedad_anios:g} años

2. Ayuda solicitada
   - Convocatoria: {ayuda.nombre}
   - Plazo de solicitud: del {ayuda.fecha_apertura:%d/%m/%Y}
     al {ayuda.fecha_cierre:%d/%m/%Y}
   - Importe máximo de la ayuda: {ayuda.importe_maximo:,.2f} €

3. Inversión prevista
   La empresa prevé una inversión de {inversion:,.2f} € destinada a
   [DESCRIBIR EL PROYECTO: qué se va a hacer, con qué medios y en qué
   plazo].

4. Justificación del encaje
   La empresa cumple los requisitos básicos de la convocatoria:
   antigüedad mínima de {ayuda.antiguedad_minima_anios:g} años, máximo de
   {ayuda.max_empleados} empleados y actividad en un sector admitido
   ({empresa.sector}). [COMPLETAR: impacto esperado del proyecto en la
   empresa y en su entorno].

5. Declaración
   La empresa declara que los datos aportados son veraces y se
   compromete a justificar la inversión en los términos de la
   convocatoria.

   [Lugar y fecha] — [Nombre y firma de la persona representante]
"""


if __name__ == "__main__":
    # Ejemplo ficticio, sin datos reales de clientes.
    empresa_ejemplo = Empresa(
        nombre="Microempresa de ejemplo",
        sector="comercio",
        empleados=6,
        antiguedad_anios=3,
        provincia="Madrid",
    )
    ayuda_ejemplo = Ayuda(
        nombre="Ayuda de crecimiento de enero",
        sectores={"comercio", "hostelería", "servicios"},
        antiguedad_minima_anios=1,
        max_empleados=10,
        fecha_apertura=date(2027, 1, 1),
        fecha_cierre=date(2027, 1, 31),
        importe_maximo=20_000,
    )
    print(generar_memoria(empresa_ejemplo, ayuda_ejemplo, inversion=35_000))
