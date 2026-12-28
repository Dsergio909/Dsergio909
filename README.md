Analizo datos para ver dónde se demora un proceso y uso IA para automatizar tareas repetidas. Estudié Negocios Internacionales.<br>
**Busco trabajo remoto o híbrido** en análisis de datos, automatización de procesos, operaciones con IA o contenido con IA.

El código de mis proyectos lo escribe la IA, casi siempre Claude. Yo defino el problema, pongo las reglas y reviso las cifras.

[Hoja&nbsp;de&nbsp;vida](https://dsergio909.github.io/cv/Sergio_Garcia_Celis_Hoja_de_vida.pdf)&emsp;[Portafolio](https://dsergio909.github.io/)&emsp;[LinkedIn](https://linkedin.com/in/sergio-david-garcia-celis-836b8a250)&emsp;[dsergio909@gmail.com](mailto:dsergio909@gmail.com)&emsp;[English](README.en.md)

## Los pedidos que llegan tarde se atascan en&nbsp;la&nbsp;transportadora

<p><picture>
  <source media="(max-width: 590px), (min-width: 768px) and (max-width: 890px)" srcset="assets/pedido-cel.svg">
  <source media="(max-width: 1255px)" srcset="assets/pedido-med.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/pedido-osc.svg">
  <img src="assets/pedido.svg" width="100%" alt="Días promedio de un pedido, a la misma escala. Llegó a tiempo: 3,0 días de despacho y 8,0 en la transportadora, 11,0 en total. Llegó tarde: 6,0 días de despacho y 27,9 en la transportadora, 33,9 en total.">
</picture></p>

Revisé 99.441 pedidos de Olist, una tienda en línea de Brasil, con SQL y Power BI. El despacho es aprobar el pago y alistar el pedido. El 6,8&nbsp;% de las entregas llega tarde, y en el 77,6&nbsp;% de esas el vendedor había despachado a tiempo. Con una semana o más de retraso, la nota del cliente baja de 4,29 a 1,73 sobre 5.

[Código y resultados](https://github.com/Dsergio909/olist-logistica-sql)&emsp;[Tablero en PDF](https://github.com/Dsergio909/olist-logistica-sql/blob/main/tablero.pdf)

## Un Excel que arma los envíos, en uso desde&nbsp;noviembre

| Entró | Envío | Lo que anota Excel el 4 de diciembre |
| :--- | :--- | :--- |
| 3 dic, 15:20 | Paquete | Pendiente de día anterior |
| 4 dic, 11:59 | Paquete | Pendiente hoy |
| 4 dic, 12:00 | Caja | Pendiente envío después de corte |

Es un proyecto independiente para un usuario real, en uso desde el 23 de noviembre de 2026. Antes los pedidos llegaban sueltos por mensajes y cada guía se armaba a mano. Ahora entran por un formulario y Excel arma la plantilla para la transportadora, con ciudad, peso y tarifa. A las 12:00 cierra el corte: por eso un minuto cambia la nota. La tabla sale de la copia pública, con datos inventados.

[Código y Excel de muestra](https://github.com/Dsergio909/solicitudes-envio-demo)

## De 13 tareas a mano a 6, en una admisión de ejemplo

<p><picture>
  <source media="(max-width: 590px), (min-width: 768px) and (max-width: 890px)" srcset="assets/tareas-cel.svg">
  <source media="(max-width: 1255px)" srcset="assets/tareas-med.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/tareas-osc.svg">
  <img src="assets/tareas.svg" width="100%" alt="Las tareas a mano de una admisión de ejemplo. Ya no se hacen a mano 8, que salen tachadas: copiar los datos a Excel, revisar si ya estaba, actualizar la fila, pedir lo que falta, completar la fila, revisar los cupos, avisar que no hay cupo y anotar el resultado. Siguen a mano 5: escribir para agendar, agendar la entrevista, entrevistar, decidir la admisión y comunicar la decisión. Hay 1 nueva: revisar lo dudoso. Antes: 8 más 5, 13. Ahora: 5 más 1, 6.">
</picture></p>

El instituto y los datos son inventados. Usé n8n, HubSpot y Airtable. Aquí no puse IA: lo dudoso le llega a una persona con el motivo. En un simulador, 60&nbsp;de&nbsp;60 solicitudes terminaron donde debían. En cuentas reales de HubSpot y Airtable probé 12 solicitudes inventadas: 7&nbsp;entraron al CRM, 4&nbsp;fueron a revisión y 1&nbsp;era repetida.

[Código](https://github.com/Dsergio909/embudo-admision-crm)&emsp;[El proceso antes y después](https://github.com/Dsergio909/embudo-admision-crm/blob/main/proceso/README.md)

## Supplier Radar frena un cambio de cuenta sospechoso

<p><picture>
  <source media="(max-width: 590px), (min-width: 768px) and (max-width: 890px)" srcset="assets/radar-cel.svg">
  <source media="(max-width: 1255px)" srcset="assets/radar-med.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/radar-osc.webp">
  <img src="assets/radar.webp" width="100%" alt="Dos recortes de la pantalla de Supplier Radar. En uno, un correo urgente de Compras Papelería Andina pide actualizar la cuenta bancaria para el próximo pago. En el otro, la decisión dice que requiere revisión: Gmail no pudo verificar quién envió el correo, no se acepta por correo y hay que llamar al número que ya está en la ficha del proveedor.">
</picture></p>

Supplier Radar lee los correos y documentos de los proveedores. Aquí la cuenta no cambia hasta que una persona llame al proveedor y lo confirme. Decide con reglas, no con IA. En pruebas, de 201 fotos difíciles de documentos leyó bien 159; las dudosas las deja para una persona, y no registró ninguna con errores. Apps Script, datos ficticios.

[Probar la demo](https://dsergio909.github.io/supplier-radar/)&emsp;[Código](https://github.com/Dsergio909/supplier-radar)

## Agentes y reels para un&nbsp;taller&nbsp;3D

<picture><source media="(max-width: 590px), (min-width: 768px) and (max-width: 890px)" srcset="assets/gata-y-arete.webp" width="520"><img align="right" src="assets/gata-y-arete.webp" width="300" alt="Dos cuadros del mismo reel: una gata blanca con flores rojas, hecha con IA, y un arete con forma de gata calavera, sacado de Blender"></picture>

Colaboro con FoxyMaker3D. Uso agentes de IA para diseño y marketing, conectados a Blender y DaVinci Resolve (por MCP) y a Bambu Studio. Aprendí a definir bien la tarea antes de lanzar más agentes: con 9 bien acotados terminaron los 9; de 189 lanzados a la vez, 165&nbsp;no&nbsp;terminaron.

En los reels el producto sale de Blender, porque la IA lo deforma. Aquí la gata es de IA y el arete es un render del modelo real.

[El caso de los agentes](https://dsergio909.github.io/#caso-foxy)&emsp;[Los reels](https://dsergio909.github.io/#contenido)&emsp;[Plantilla&nbsp;de&nbsp;costos](https://github.com/Dsergio909/taller3d-costos), datos&nbsp;inventados<br clear="all">

## Otros trabajos

- [Exportaciones de Colombia](https://github.com/Dsergio909/comercio-exterior-colombia): 13,3&nbsp;% más de enero a septiembre de 2026 que en esos meses de 2025, y el oro explica más de la mitad del aumento. Revisé 3.706.749 registros del DANE con SQL y Power BI, y las 13 cifras que comparé cuadran con sus boletines (con menos de 0,5&nbsp;% de diferencia).
- [Ingresos en GA4](https://github.com/Dsergio909/ga4-cuadre-embudo-bigquery): en una tienda en línea (muestra pública de Google) encontré 320 registros de compra repetidos, que inflan los ingresos en unos 21.500 dólares.
- [Vuelos nacionales](https://github.com/Dsergio909/vuelos-colombia): en 2023 dejaron de volar Viva y Ultra. De los pasajeros nacionales, Avianca y LATAM llevaron el 62,3&nbsp;% en 2022 y el 77,9&nbsp;% en 2023.
- [Supplier Scout](https://github.com/Dsergio909/supplier-scout) ([demo](https://dsergio909.github.io/supplier-scout/)): busca proveedores en los contratos del Estado. Revisé por NIT 58 resultados de 12 búsquedas reales y los 58 tienen contratos.
- [Conciliación de recaudos](https://github.com/Dsergio909/pad-conciliacion-recaudos): Power Automate cruza los extractos de 3 bancos con las facturas pendientes. Datos inventados.
- [Mesa de Cotejo](https://github.com/Dsergio909/mesa-de-cotejo) ([demo](https://dsergio909.github.io/mesa-de-cotejo/)): ayuda a contestar a tiempo reclamos por suplantación. El código calcula el plazo, no la IA. Datos ficticios.

Uso SQL (DuckDB y BigQuery), Power BI, Excel, Python básico, n8n, Power Automate, Apps Script, HubSpot, Airtable y Claude Code.
