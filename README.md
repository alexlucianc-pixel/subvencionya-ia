# SubvenciónYa — IA aplicada.

Problema: miles de ayudas para pymes quedan sin pedir por desconocimiento y papeleo. Solución: sistema con IA que vigila convocatorias oficiales, cruza requisitos con el perfil de cada empresa, prepara la memoria y la solicitud, y controla plazos. El cliente solo revisa y firma. Modelo: cobro solo a éxito. Estado: marca, web con formulario, panel de clientes y primera tanda de empresas contactadas.

## Arquitectura

- **Radar de convocatorias oficiales:** vigilancia continua de las fuentes oficiales para detectar nuevas ayudas, cambios y fechas clave.
- **Cruce de requisitos con el perfil de empresa:** comparación automática de las bases de cada convocatoria con las características de la empresa para identificar encajes reales.
- **Generación de memoria con IA:** preparación asistida de la memoria y de la documentación de la solicitud a partir de los datos de la empresa.
- **Control de plazos y requerimientos:** seguimiento de vencimientos, subsanaciones y requerimientos para que ningún trámite quede fuera de plazo.
- **Panel de clientes:** espacio de seguimiento donde cada empresa consulta sus ayudas detectadas, el estado de sus solicitudes y las acciones pendientes.

## Cómo funciona

1. La empresa completa su perfil con los datos básicos de su actividad.
2. El radar detecta convocatorias oficiales y el sistema cruza sus requisitos con ese perfil.
3. La IA prepara la memoria y la solicitud; el cliente solo revisa y firma.
4. El sistema controla plazos y requerimientos hasta la resolución de la ayuda.

## Stack

- **Datos:** fuentes oficiales de convocatorias y perfiles de empresa estructurados.
- **Automatización:** procesos programados de vigilancia, cruce de requisitos y avisos de plazos.
- **Agentes IA:** agentes especializados en analizar bases, valorar encajes y redactar memorias.
- **Web:** página pública con formulario de captación de empresas interesadas.
- **Panel:** panel de clientes para seguir ayudas, solicitudes y vencimientos.
- **Correo:** comunicaciones y recordatorios de plazos y requerimientos.

## Modelo de negocio

Cobro solo a éxito: un 10% de la ayuda concedida. Si la ayuda no se concede, no se cobra.

## Estado y próximos pasos

Estado actual: marca definida, web con formulario, panel de clientes y primera tanda de empresas contactadas.

Próximos pasos: ampliar la cobertura del radar de convocatorias, afinar el cruce de requisitos, seguir automatizando la generación de memorias y reforzar el control de plazos y requerimientos.

## Cómo ejecutarlo

Requiere Python 3.10 o superior. Sin dependencias en tiempo de ejecución: solo biblioteca estándar.

Ejecutar el ejemplo del radar (microempresa ficticia de Madrid y ayuda de crecimiento de enero):

```bash
python radar.py
```

Generar el borrador de memoria de ejemplo (requiere revisión humana):

```bash
python memoria.py
```

Ejecutar los tests (instala pytest si no lo tienes):

```bash
python -m pip install pytest
pytest
```

## Estructura del proyecto

```text
subvencionya-ia/
├── README.md          # Presentación, arquitectura y modelo de negocio
├── radar.py           # Dataclasses Empresa y Ayuda, encaja() y honorarios()
├── memoria.py         # Borrador de memoria de solicitud (revisión humana)
├── test_radar.py      # Tests con pytest de encaja() y honorarios()
├── requirements.txt   # Sin dependencias; pytest comentado para los tests
└── .gitignore         # .gitignore estándar de Python
```
