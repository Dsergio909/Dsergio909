# CLAUDE.md

README del perfil de GitHub de Sergio Garcia. Cinco casos, cada uno con su prueba a la vista, y una lista corta de otros trabajos.

## Cómo está hecho
- `README.md`: español. Es lo que se ve en el perfil.
- `README.en.md`: inglés. Se abre desde el enlace «English», en la vista de archivo de GitHub.
- `assets/`: las imágenes. Las que llevan `-en` son del inglés.
- `scripts/dibujos/dibujar.py`: hace `pedido*.svg` y `tareas*.svg` en los dos idiomas (necesita `fonttools`). Los textos y los datos están al comienzo del archivo.
- `radar*`: recortes de la pantalla real de la demo de Supplier Radar. No se les cambia ninguna palabra: si la demo cambia, se toman otra vez.
- La tabla de Solicitudes de envío sale de la copia pública de ese repositorio (hoja `Gestion Masiva`, filas 55, 58 y 59).
- `gata-y-arete.webp`: dos cuadros de un reel. La gata es de IA; el arete, un render de Blender.

Cada figura tiene cuatro versiones: clara, `-osc` (tema oscuro), `-med` (tableta o media pantalla) y `-cel` (teléfono). `-med` y `-cel` llevan los dos temas adentro.

## Cortes de ancho
Los dos README usan cortes distintos porque GitHub les da columnas distintas (medido el 26 y el 27 de diciembre de 2026).
- Perfil: `-cel` hasta 590 px y de 768 a 890; `-med` hasta 1255.
- Vista de archivo, en inglés: `-cel` hasta 590; `-med` hasta 919 y de 1012 a 1176.
- Una `source` nunca mezcla ancho y color: si alguien fija GitHub en oscuro, GitHub la enciende sin mirar el ancho.

## Cómo se prueba
- `python scripts/dibujos/dibujar.py` termina sin error. Se detiene si un texto se sale o se encima.
- Se miran los dos README en claro y en oscuro, en computador, a media pantalla y en teléfono.
- Cada cifra sale del repositorio de su proyecto (las de los agentes, del portafolio) y es la misma en español y en inglés.
- Ninguna imagen de `assets/` queda sin usar.

## Qué no tocar
- El rojo: solo marca lo que salió mal o se frenó.
- Nada de fondos oscuros con neón, consola, insignias ni tarjetas repetidas. El estilo anterior se retiró a pedido de Sergio.
- Su apellido va sin tilde: «Garcia».
- Nunca van teléfonos, claves ni direcciones.
- Sergio colabora con FoxyMaker3D; no es el dueño.
