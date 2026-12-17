# Demo técnica de SubvenciónYa

Recorrido paso a paso con una empresa ficticia: introduce sus datos, recibe las ayudas compatibles con un análisis fundamentado y obtiene el borrador de memoria para revisar.

> Todos los datos de esta demo son ficticios. No hay datos reales de clientes ni métricas de precisión: el análisis se fundamenta en reglas explícitas y comprobables.

![Diagrama del flujo](arquitectura.png?v=3)

*Captura enlazada: diagrama del flujo Radar → Cruce IA → Memoria → Cliente → Control (`arquitectura.png`). No hay capturas del panel en este repositorio; más abajo se describe qué mostraría cada pantalla.*

## Paso 1. La empresa introduce sus datos

En la web, la empresa completa el formulario de perfil. Entrada de ejemplo:

```json
{
  "nombre": "Microempresa de ejemplo",
  "sector": "comercio",
  "empleados": 6,
  "antiguedad_anios": 3,
  "provincia": "Madrid",
  "inversion_prevista_eur": 35000
}
```

*Pantalla descrita: formulario web con campos de sector, empleados, antigüedad, provincia e inversión prevista. Al enviarlo, el perfil queda guardado y estructurado.*

## Paso 2. El radar detecta convocatorias y el sistema cruza requisitos

El radar registra las convocatorias oficiales y el motor de cruce las compara con el perfil. Convocatoria ficticia de ejemplo:

```json
{
  "nombre": "Ayuda de crecimiento de enero",
  "sectores": ["comercio", "hostelería", "servicios"],
  "antiguedad_minima_anios": 1,
  "max_empleados": 10,
  "fecha_apertura": "2027-01-01",
  "fecha_cierre": "2027-01-31",
  "importe_maximo_eur": 20000
}
```

Salida del núcleo de ejemplo de este repositorio:

```console
$ python radar.py
Microempresa de ejemplo encaja en: Ayuda de crecimiento de enero
Honorarios si se concede el máximo: 2,000.00 €
```

## Paso 3. La empresa recibe ayudas compatibles con análisis fundamentado

No se entrega solo un «sí encaja»: cada requisito se justifica con el dato de la empresa frente al de la convocatoria.

| Requisito de la ayuda | Dato de la empresa | Resultado |
| --- | --- | --- |
| Antigüedad mínima: 1 año | 3 años | ✅ Cumple |
| Máximo de empleados: 10 | 6 empleados | ✅ Cumple |
| Sector admitido: comercio, hostelería o servicios | comercio | ✅ Cumple |
| Plazo abierto: 01/01/2027–31/01/2027 | Evaluación dentro de plazo (15/01/2027) | ✅ Cumple |
| Importe máximo: 20,000.00 € | Inversión prevista: 35,000.00 € | ℹ️ La ayuda cubriría parte de la inversión |

**Conclusión del análisis:** la empresa encaja en la ayuda. Si se concediera el importe máximo, los honorarios serían el 10 % (2,000.00 €), cobrados solo a éxito.

*Pantalla descrita: en el panel de clientes, la ayuda aparecería como tarjeta con su plazo, importe máximo y esta tabla de requisitos, para que la empresa entienda por qué encaja antes de decidir.*

Si algún requisito fallara (por ejemplo, antigüedad de 0,5 años o 25 empleados), el cruce lo descartaría y el análisis mostraría qué requisito no se cumple; esos casos están cubiertos por los tests de `test_radar.py`.

## Paso 4. Borrador de memoria con revisión humana

Si la empresa decide presentarse, se genera el borrador de la memoria:

```console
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

Una persona revisa y completa el borrador, y el cliente lo valida y firma. La IA no presenta nada por su cuenta.

## Paso 5. Seguimiento hasta la resolución

Tras la presentación, el sistema controla plazos y requerimientos con avisos por correo y el estado visible en el panel. Solo si la ayuda se concede se cobran los honorarios del 10 %.

## Cómo reproducir esta demo

```bash
python radar.py     # Paso 2: cruce de requisitos y honorarios
python memoria.py   # Paso 4: borrador de memoria
pytest              # Tests de las reglas de encaje y honorarios
```

Requiere Python 3.10 o superior; sin dependencias en tiempo de ejecución (solo biblioteca estándar) y pytest para los tests.
