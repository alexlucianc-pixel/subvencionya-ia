# Arquitectura de SubvenciónYa

Diseño del sistema que detecta ayudas para pymes, cruza requisitos con el perfil de cada empresa y prepara la solicitud con IA y revisión humana.

> Nota de honestidad: este documento describe la arquitectura del producto. En este repositorio está implementado el núcleo de ejemplo (`radar.py`, `memoria.py` y sus tests); la web, el panel y la base de datos son componentes del producto descritos aquí como diseño, no código incluido en este repo.

![Diagrama de arquitectura](arquitectura.png?v=3)

## Diagrama de componentes

```mermaid
flowchart LR
    subgraph FE["Frontend"]
        WEB["Web pública"]
        FORM["Formulario de perfil de empresa"]
        PANEL["Panel de clientes"]
    end

    subgraph BE["Backend"]
        API["API / lógica de aplicación"]
        RADAR["Radar de convocatorias oficiales"]
        CRUCE["Motor de cruce de requisitos"]
        PLAZOS["Control de plazos y requerimientos"]
        AVISOS["Avisos por correo"]
    end

    subgraph IA["Servicios de IA"]
        ANALISIS["Análisis de bases de la convocatoria"]
        MEMORIA["Generación de borrador de memoria"]
        REVISION["Revisión humana"]
    end

    subgraph DATOS["Datos"]
        DB[("Base de datos: empresas, convocatorias, solicitudes")]
        FUENTES["Fuentes oficiales de convocatorias"]
    end

    EMPRESA["Empresa"] --> WEB
    WEB --> FORM
    FORM -->|"perfil de empresa"| API
    FUENTES -->|"convocatorias y cambios"| RADAR
    RADAR --> DB
    API --> DB
    DB --> CRUCE
    CRUCE -->|"ayudas compatibles"| PANEL
    CRUCE --> ANALISIS
    ANALISIS --> MEMORIA
    MEMORIA -->|"borrador"| REVISION
    REVISION -->|"memoria revisada"| PANEL
    PANEL -->|"el cliente revisa y firma"| API
    API --> PLAZOS
    PLAZOS --> AVISOS
    AVISOS --> EMPRESA
    PANEL --> EMPRESA
```

## Componentes

| Capa | Componente | Responsabilidad |
| --- | --- | --- |
| Frontend | Web pública | Presentar el servicio y captar empresas interesadas |
| Frontend | Formulario | Recoger el perfil de la empresa: sector, tamaño, antigüedad, territorio e inversión prevista |
| Frontend | Panel de clientes | Mostrar ayudas compatibles, estado de solicitudes, plazos y acciones pendientes |
| Backend | Radar de convocatorias | Vigilar fuentes oficiales y registrar convocatorias nuevas, cambios y fechas clave |
| Backend | Motor de cruce | Comparar requisitos (antigüedad, empleados, sector, plazo) con el perfil de cada empresa |
| Backend | Control de plazos | Seguir vencimientos, subsanaciones y requerimientos hasta la resolución |
| Backend | Avisos por correo | Recordar plazos y requerimientos a tiempo |
| Datos | Base de datos | Guardar perfiles de empresa, convocatorias, encajes y estado de cada solicitud |
| IA | Análisis de bases | Interpretar los requisitos de la convocatoria para el cruce y la memoria |
| IA | Generación de memoria | Redactar el borrador de la memoria a partir de empresa, ayuda e inversión |
| IA + persona | Revisión humana | Revisar y completar el borrador antes de presentarlo; la IA no presenta nada por su cuenta |

## Flujo de información paso a paso

1. **Captación:** la empresa llega a la web y completa el formulario con su perfil.
2. **Registro:** el backend guarda el perfil estructurado en la base de datos.
3. **Vigilancia:** el radar consulta las fuentes oficiales y registra convocatorias nuevas o modificadas, con sus plazos.
4. **Cruce:** el motor de cruce compara cada convocatoria con el perfil de la empresa (antigüedad mínima, máximo de empleados, sector admitido y plazo abierto) y descarta lo que no encaja.
5. **Notificación del encaje:** las ayudas compatibles aparecen en el panel de clientes y se avisa a la empresa.
6. **Preparación asistida:** si la empresa quiere presentarse, el servicio de IA analiza las bases y genera el borrador de la memoria.
7. **Revisión humana:** una persona revisa y completa el borrador; el cliente lo valida y firma.
8. **Presentación y seguimiento:** la solicitud se presenta por el canal oficial y el control de plazos vigila subsanaciones y requerimientos, con avisos por correo.
9. **Resolución:** se registra el resultado; solo si la ayuda se concede se cobran los honorarios (10 % del importe concedido).

## Qué hay hoy en este repositorio

- `radar.py`: dataclasses `Empresa` y `Ayuda`, función `encaja()` con las reglas del paso 4 y `honorarios()` con el 10 % solo a éxito.
- `memoria.py`: generación del borrador de memoria del paso 6, marcado como «requiere revisión humana».
- `test_radar.py`: tests automatizados de las reglas de encaje y de los honorarios.
- `arquitectura.png`: diagrama visual del flujo (Radar → Cruce IA → Memoria → Cliente → Control).

Sin datos reales de clientes: todos los ejemplos del repositorio son ficticios.
