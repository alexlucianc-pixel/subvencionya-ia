# Política de seguridad

## Alcance

Este repositorio es el núcleo de ejemplo de SubvenciónYa: código Python
con datos ficticios. No contiene datos de clientes, credenciales ni
certificados, y nunca debe contenerlos.

## Cómo informar de un problema

Si encuentras una vulnerabilidad o un dato sensible publicado por error:

1. No abras un issue público con los detalles.
2. Escribe a **subvencioya@gmail.com** con el asunto
   `Seguridad subvencionya-ia`, describiendo el problema y cómo
   reproducirlo, sin adjuntar datos reales de terceros.
3. Si el problema es un dato publicado en el repositorio, indícalo en el
   correo sin copiar el dato en el mensaje.

Se revisará el aviso y se responderá por el mismo correo.

## Buenas prácticas del proyecto

- Sin secretos en el código: las claves van en variables de entorno y
  `.env` está en `.gitignore`.
- Los borradores generados requieren revisión humana antes de
  presentarse; ningún documento se presenta de forma automática.
- Los tests de GitHub Actions se ejecutan con permisos de solo lectura.
