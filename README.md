# SubvenciónYa — IA aplicada a ayudas para pymes

> **Que ninguna pyme pierda una ayuda por desconocimiento o papeleo.** SubvenciónYa vigila las convocatorias oficiales, cruza los requisitos con el perfil de cada empresa y prepara la solicitud: el cliente solo revisa y firma.

[![Tests](https://github.com/alexlucianc-pixel/subvencionya-ia/actions/workflows/tests.yml/badge.svg)](https://github.com/alexlucianc-pixel/subvencionya-ia/actions/workflows/tests.yml) ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![IA aplicada](https://img.shields.io/badge/IA-aplicada-7C3AED) ![Automatización](https://img.shields.io/badge/Automatizaci%C3%B3n-datos_y_procesos-0EA5E9) ![Estado](https://img.shields.io/badge/Estado-en_producci%C3%B3n-16A34A)

## Enlaces

- 🌐 **Web:** [SubvenciónYa](https://subvencionya.pages.dev/)
- 📸 **Instagram:** [@subvencionya](https://www.instagram.com/subvencionya/)
- 🏗️ **Arquitectura:** [ARQUITECTURA.md](ARQUITECTURA.md) — diagrama Mermaid, componentes y flujos paso a paso
- 🎬 **Demo técnica:** [DEMO.md](DEMO.md) — recorrido con empresa ficticia, entradas, salidas y análisis fundamentado

## Producto en producción

SubvenciónYa está operativo como servicio. Lo que funciona hoy:

- **Web pública con formulario de auditoría:** las empresas dejan sus datos en un formulario (Google Forms) y cada envío genera un aviso por correo para su revisión.
- **Panel privado de clientes operativo:** seguimiento de ayudas detectadas, estado de solicitudes, plazos y acciones pendientes.
- **Correo del proyecto:** canal de comunicación con empresas y de avisos de plazos y requerimientos.
- **Instagram con publicaciones programadas:** contenido de captación y divulgación sobre ayudas para pymes.
- **Captación por correo en marcha:** contacto proactivo con empresas que pueden encajar en convocatorias abiertas.
- **Agentes de IA en el flujo de trabajo:** preparan el análisis de encaje y los borradores de memoria, siempre con revisión humana antes de presentar nada.

Sin credenciales ni datos de clientes en este repositorio: el producto en producción y sus datos viven fuera del código público.

## Repositorio público

Este repositorio es la parte pública y verificable del proyecto:

- **Núcleo de lógica de negocio en Python:** `radar.py` (reglas de encaje empresa–ayuda y honorarios solo a éxito) y `memoria.py` (generación del borrador de memoria con revisión humana).
- **Arquitectura de referencia:** [ARQUITECTURA.md](ARQUITECTURA.md) con diagrama Mermaid y flujos, y [DEMO.md](DEMO.md) con la demo técnica paso a paso.
- **Tests automatizados:** `test_radar.py` y `test_memoria.py` cubren las reglas de encaje, los honorarios y la generación de memorias.

El código público usa datos ficticios en sus demostraciones; la operación real con clientes no se expone aquí.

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

Recorrido completo con entradas y salidas de demostración en [DEMO.md](DEMO.md).

## Stack

| Área | Enfoque |
| --- | --- |
| **Datos** | Fuentes oficiales de convocatorias y perfiles de empresa estructurados |
| **Automatización** | Procesos programados de vigilancia, cruce de requisitos y avisos de plazos |
| **Agentes IA** | Agentes especializados en analizar bases, valorar encajes y redactar memorias |
| **Web** | Página pública con formulario de auditoría (Google Forms con aviso por correo) |
| **Panel** | Panel privado de clientes para seguir ayudas, solicitudes y vencimientos |
| **Correo** | Correo del proyecto, captación y recordatorios de plazos y requerimientos |
| **Repositorio público** | Núcleo en Python 3.10+ con biblioteca estándar y tests con pytest |

## Estructura del proyecto

```text
subvencionya-ia/
├── README.md               # Presentación, arquitectura y modelo de negocio
├── ARQUITECTURA.md          # Detalle de la arquitectura del sistema
├── DEMO.md                  # Demostración del flujo con datos ficticios
├── arquitectura.png        # Diagrama de arquitectura del sistema
├── radar.py                # Dataclasses Empresa y Ayuda, encaja() y honorarios()
├── memoria.py              # Borrador de memoria de solicitud (revisión humana)
├── test_radar.py           # Tests con pytest de encaja() y honorarios()
├── test_memoria.py         # Tests con pytest del borrador de memoria
├── examples/
│   └── ejemplo_completo.py # Flujo completo con datos ficticios
├── pyproject.toml          # Metadatos y configuración de pytest y ruff
├── requirements.txt        # Sin dependencias; pytest comentado para los tests
├── CONTRIBUTING.md         # Cómo contribuir y comprobaciones previas
├── SECURITY.md             # Cómo informar de un problema de seguridad
├── CHANGELOG.md            # Registro de cambios por versión
├── .github/
│   ├── workflows/tests.yml # CI: tests en Python 3.10–3.13 en cada push y PR
│   ├── ISSUE_TEMPLATE/     # Plantillas de error y de propuesta de mejora
│   └── pull_request_template.md
└── .gitignore              # .gitignore estándar de Python
```

## Cómo ejecutarlo

El núcleo público requiere Python 3.10 o superior. Sin dependencias en tiempo de ejecución: solo biblioteca estándar.

Ejecutar la demostración del radar (microempresa ficticia de Madrid y ayuda de crecimiento de enero):

```bash
python radar.py
```

Generar el borrador de memoria de demostración (requiere revisión humana):

```bash
python memoria.py
```

Ejecutar los tests (instala pytest si no lo tienes):

```bash
python -m pip install pytest
pytest
```

## Demo rápida

Salida de demostración con datos ficticios (microempresa de Madrid y ayuda de crecimiento de enero):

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

- **Tests automatizados:** 12 funciones de test (14 casos en total, con los casos parametrizados de plazo cerrado y de inversión no válida) entre `test_radar.py` — encaje, antigüedad insuficiente, demasiados empleados, sector no admitido, plazo cerrado y honorarios — y `test_memoria.py` — aviso de revisión humana, datos de empresa y ayuda, huecos a completar e inversión no válida.
- **Cómo ejecutarlos:**

```bash
python -m pip install pytest
pytest
```

- **Demostraciones ejecutables:** `python radar.py` y `python memoria.py` reproducen la salida ficticia de la demo rápida.
- **Métricas de precisión: pendientes de datos reales.** Todavía no hay un conjunto de datos reales etiquetado con el que medir precisión o exhaustividad del cruce, así que no se publica ninguna cifra de ese tipo.

## Qué demuestra este proyecto del autor

- **Datos:** modelado de perfiles de empresa y convocatorias como estructuras tipadas (`dataclasses`) y reglas de encaje explícitas y comprobables.
- **Automatización:** un flujo operativo de vigilancia, cruce, preparación y control de plazos, con captación y avisos por correo ya en marcha.
- **IA aplicada:** uso de la IA donde aporta valor real — analizar bases y redactar borradores — con revisión humana como parte del diseño, no como parche.
- **Producto:** problema concreto, cliente claro, modelo de negocio simple (10 % solo a éxito) y un servicio en producción: web con formulario de auditoría, panel privado de clientes, correo del proyecto, Instagram y captación activa.
- **Ingeniería:** código limpio y comentado en español, tests con pytest que cubren los casos límite y documentación pensada para que otra persona pueda ejecutar el núcleo público en minutos.

## Estado y próximos pasos

**Estado actual:** producto en producción (web con formulario de auditoría y aviso por correo, panel privado de clientes operativo, correo del proyecto, Instagram con publicaciones programadas, captación por correo en marcha y agentes de IA con revisión humana) y repositorio público con el núcleo de lógica de negocio, la arquitectura de referencia y los tests.

**Próximos pasos:**

- Ampliar la cobertura del radar a más fuentes oficiales y tipos de convocatoria.
- Afinar el cruce de requisitos con más reglas por tipo de ayuda.
- Escalar la captación y el seguimiento de empresas manteniendo la revisión humana.
- Reforzar los avisos anticipados de plazos y requerimientos.
- Medir la calidad de los encajes cuando haya datos reales etiquetados.

## Limitaciones y privacidad

- Este repositorio es el núcleo de ejemplo del sistema, con datos ficticios: no contiene datos de clientes ni debe contenerlos.
- Las reglas de encaje son las básicas (antigüedad, tamaño, sector y plazo); cada convocatoria real puede añadir requisitos propios que hay que revisar en sus bases oficiales.
- Ningún borrador se presenta de forma automática: la memoria requiere revisión humana y la solicitud la firma y presenta el cliente con su certificado.
- Sin licencia de código abierto por ahora: el código se muestra como portfolio y no se concede permiso de reutilización hasta que el autor decida la licencia.

## Contribuir

Consulta [CONTRIBUTING.md](CONTRIBUTING.md): entorno local, comprobaciones antes de enviar y estilo del proyecto. Los tests se ejecutan automáticamente en GitHub Actions en cada push y pull request.

## Seguridad

Si encuentras un problema de seguridad, no lo publiques en un issue: sigue [SECURITY.md](SECURITY.md).

## Registro de cambios

Los cambios por versión están en [CHANGELOG.md](CHANGELOG.md).

---

*Producto en producción; repositorio público con el núcleo de lógica de negocio. Todos los datos de este repositorio son ficticios; no contiene credenciales ni datos de clientes. Los borradores generados requieren revisión humana antes de su presentación.*

## Licencia

© 2026 Alexandru Lucian Cretu Zenovei. Todos los derechos reservados. Este repositorio se publica solo para revisión y portfolio: no se concede licencia para copiarlo, modificarlo, distribuirlo ni usarlo comercialmente sin permiso previo por escrito. Ver [LICENSE](LICENSE).

## Chatbox web con IA

La web incorpora un chatbox de atención con IA para resolver dudas de pymes sobre ayudas y orientarlas hacia la auditoría. El backend del chat es un Cloudflare Worker ([`chat-worker.js`](chat-worker.js)) que:

- Recibe el historial de mensajes por `POST` en JSON y responde en JSON.
- Usa el modelo **Llama 3.3 70B** (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`) a través del binding `env.AI` de Workers AI.
- Aplica un prompt de sistema que limita el asistente a ayudas y subvenciones para pymes en España, con tono claro y sin inventar convocatorias ni importes: si no está seguro, deriva a la auditoría.
- Limita el historial a los últimos 10 mensajes y la respuesta a 400 tokens.

Sin claves ni datos en el código: el acceso al modelo va por el binding del Worker, sin credenciales en el repositorio, y el chat no guarda datos de clientes.
