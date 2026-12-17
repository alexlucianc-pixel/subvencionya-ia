# SubvenciónYa — IA aplicada a ayudas para pymes

> **Que ninguna pyme pierda una ayuda por desconocimiento o papeleo.** SubvenciónYa vigila las convocatorias oficiales, cruza los requisitos con el perfil de cada empresa y prepara la solicitud: el cliente solo revisa y firma.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![IA aplicada](https://img.shields.io/badge/IA-aplicada-7C3AED) ![Automatización](https://img.shields.io/badge/Automatizaci%C3%B3n-datos_y_procesos-0EA5E9) ![Estado](https://img.shields.io/badge/Estado-en_desarrollo-F59E0B)

## Enlaces

- 🌐 **Web:** [SubvenciónYa](https://muse.ai/s/pagina-web-de-servicios-xvz7sixnxrxkwxqxh/VvL2FDv_ZmhTF0cwkBT9eq_2Crgc4sITWZsCcZM73xE)
- 📸 **Instagram:** [@subvencionya](https://www.instagram.com/subvencionya/)
- 🏗️ **Arquitectura:** [ARQUITECTURA.md](ARQUITECTURA.md) — diagrama Mermaid, componentes y flujos paso a paso
- 🎬 **Demo técnica:** [DEMO.md](DEMO.md) — recorrido con empresa ficticia, entradas, salidas y análisis fundamentado

## El problema

Las ayudas para pymes se publican repartidas entre distintas administraciones y organismos, con plazos a menudo cortos y requisitos escritos en lenguaje administrativo. Para una microempresa o una pyme sin equipo dedicado a subvenciones, el coste de estar al día, entender las bases y preparar la documentación compite directamente con el día a día del negocio.

El resultado es conocido en el sector: convocatorias que se conocen tarde, solicitudes que no se presentan por falta de tiempo y requerimientos que se pierden entre el correo y los vencimientos. Sin necesidad de cifras espectaculares, el problema es de información, de plazos y de papeleo — tres cosas que un sistema bien automatizado puede vigilar mejor que una persona a tiempo parcial.

## La solución

SubvenciónYa convierte ese proceso en un flujo continuo y asistido por IA:

- **Detecta:** un radar vigila las fuentes oficiales y registra nuevas convocatorias, cambios y fechas clave.
- **Cruza:** cada ayuda se compara con el perfil de la empresa (sector, tamaño, antigüedad, territorio) para quedarse solo con encajes reales.
- **Prepara:** la IA genera el borrador de la memoria y de la solicitud a partir de los datos de la empresa, siempre con revisión humana antes de presentar.
- **Controla:** seguimiento de plazos, subsanaciones y requerimientos hasta la resolución.

**Modelo de negocio:** cobro solo a éxito, un 10 % de la ayuda concedida. Si la ayuda no se concede, no se cobra.

## Arquitectura

![Arquitectura](arquitectura.png?v=3)

- **Radar de convocatorias oficiales:** vigilancia continua de las fuentes oficiales para detectar nuevas ayudas, cambios y fechas clave.
- **Cruce de requisitos con el perfil de empresa:** comparación automática de las bases de cada convocatoria con las características de la empresa para identificar encajes reales.
- **Generación de memoria con IA:** preparación asistida de la memoria y de la documentación de la solicitud a partir de los datos de la empresa, con revisión humana obligatoria.
- **Control de plazos y requerimientos:** seguimiento de vencimientos, subsanaciones y requerimientos para que ningún trámite quede fuera de plazo.
- **Panel de clientes:** espacio de seguimiento donde cada empresa consulta sus ayudas detectadas, el estado de sus solicitudes y las acciones pendientes.

Detalle completo con diagrama Mermaid en [ARQUITECTURA.md](ARQUITECTURA.md).

## Cómo funciona

1. La empresa completa su perfil con los datos básicos de su actividad.
2. El radar detecta convocatorias oficiales y el sistema cruza sus requisitos con ese perfil.
3. La IA prepara la memoria y la solicitud; el cliente solo revisa y firma.
4. El sistema controla plazos y requerimientos hasta la resolución de la ayuda.

Recorrido completo con entradas y salidas de ejemplo en [DEMO.md](DEMO.md).

## Stack

| Área | Enfoque |
| --- | --- |
| **Datos** | Fuentes oficiales de convocatorias y perfiles de empresa estructurados |
| **Automatización** | Procesos programados de vigilancia, cruce de requisitos y avisos de plazos |
| **Agentes IA** | Agentes especializados en analizar bases, valorar encajes y redactar memorias |
| **Web** | Página pública con formulario de captación de empresas interesadas |
| **Panel** | Panel de clientes para seguir ayudas, solicitudes y vencimientos |
| **Correo** | Comunicaciones y recordatorios de plazos y requerimientos |
| **Código de este repo** | Python 3.10+ con biblioteca estándar y tests con pytest |

## Estructura del proyecto

```text
subvencionya-ia/
├── README.md          # Presentación, arquitectura y modelo de negocio
├── ARQUITECTURA.md    # Diagrama Mermaid, componentes y flujos paso a paso
├── DEMO.md            # Demo técnica con empresa ficticia y análisis fundamentado
├── arquitectura.png   # Diagrama de arquitectura del sistema
├── radar.py           # Dataclasses Empresa y Ayuda, encaja() y honorarios()
├── memoria.py         # Borrador de memoria de solicitud (revisión humana)
├── test_radar.py      # Tests con pytest de encaja() y honorarios()
├── requirements.txt   # Sin dependencias; pytest comentado para los tests
└── .gitignore         # .gitignore estándar de Python
```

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

## Demo rápida

Salida de ejemplo con datos ficticios (microempresa de Madrid y ayuda de crecimiento de enero):

```console
$ python radar.py
Microempresa de ejemplo encaja en: Ayuda de crecimiento de enero
Honorarios si se concede el máximo: 2,000.00 €

$ python memoria.py
BORRADOR DE MEMORIA DE SOLICITUD
⚠️ REQUIERE REVISIÓN HUMANA: este texto es un borrador generado
   automáticamente y debe revisarse y completarse antes de presentarlo.

1. Datos de la empresa solicitante
   - Nombre: Microempresa de ejemplo
   - Sector: comercio
   - Provincia: Madrid
   - Empleados: 6
   - Antigüedad: 3 años

2. Ayuda solicitada
   - Convocatoria: Ayuda de crecimiento de enero
   - Plazo de solicitud: del 01/01/2027 al 31/01/2027
   - Importe máximo de la ayuda: 20,000.00 €

3. Inversión prevista
   La empresa prevé una inversión de 35,000.00 € destinada a
   [DESCRIBIR EL PROYECTO: qué se va a hacer, con qué medios y en qué plazo].
[...]
```

Demo técnica completa en [DEMO.md](DEMO.md).

## Resultados verificables

Lo que se puede comprobar hoy en este repositorio, sin métricas inventadas:

- **Tests automatizados:** `test_radar.py` contiene 8 funciones de test (9 casos en total, porque el caso de plazo cerrado está parametrizado antes de la apertura y después del cierre) que cubren `encaja()` — caso que encaja, antigüedad insuficiente, demasiados empleados, sector no admitido y plazo cerrado — y `honorarios()` — 10 %, cero sin concesión y rechazo de importes negativos.
- **Cómo ejecutarlos:**

```bash
python -m pip install pytest
pytest
```

- **Ejemplos ejecutables:** `python radar.py` y `python memoria.py` reproducen la salida ficticia de la demo rápida.
- **Métricas de precisión: pendientes de datos reales.** Todavía no hay un conjunto de datos reales etiquetado con el que medir precisión o exhaustividad del cruce, así que no se publica ninguna cifra de ese tipo.

## Qué demuestra este proyecto del autor

- **Datos:** modelado de perfiles de empresa y convocatorias como estructuras tipadas (`dataclasses`) y reglas de encaje explícitas y comprobables.
- **Automatización:** diseño de un flujo de vigilancia, cruce, preparación y control de plazos pensado para funcionar de forma continua sin intervención manual repetitiva.
- **IA aplicada:** uso de la IA donde aporta valor real — analizar bases y redactar borradores — con revisión humana como parte del diseño, no como parche.
- **Producto:** problema concreto, cliente claro, modelo de negocio simple (10 % solo a éxito) y una primera versión ya en marcha: marca, web con formulario, panel de clientes y primera tanda de empresas contactadas.
- **Ingeniería:** código limpio y comentado en español, tests con pytest que cubren los casos límite y documentación pensada para que otra persona pueda ejecutar el proyecto en minutos.

## Estado y próximos pasos

**Estado actual:** marca definida, web con formulario, panel de clientes y primera tanda de empresas contactadas. Este repositorio recoge el núcleo de ejemplo del radar y de la generación de memorias, con datos ficticios.

**Próximos pasos:**

- Ampliar la cobertura del radar a más fuentes oficiales.
- Afinar el cruce de requisitos con más reglas por tipo de convocatoria.
- Seguir automatizando la generación de memorias manteniendo la revisión humana.
- Reforzar el control de plazos y requerimientos con avisos anticipados.
- Medir la calidad de los encajes cuando haya datos reales etiquetados.

---

*Proyecto en desarrollo. Todos los datos de este repositorio son ficticios; no contiene datos de clientes. Los borradores generados requieren revisión humana antes de su presentación.*
