# CLAUDE.md

README del perfil de GitHub de Sergio García, en español e inglés, con banner y tarjetas SVG de estilo Matrix.

## Cómo está hecho
- `README.md`: el texto. Va dos veces, primero en español y abajo en inglés.
- `assets/`: el banner, las tarjetas, las píldoras y el divisor.
- `scripts/banner/gen.py`: genera los SVG (necesita Pillow, fonttools y brotli).
- `scripts/update_live.py`: actualiza la línea «último push» del banner. Lo corre GitHub Actions una vez al día.

## Cómo se prueba
- `python scripts/update_live.py` debe terminar sin error. Si la API no responde, deja el banner igual.
- Cada tarjeta nueva se abre en el navegador y se revisa que el texto no se salga.
- Cada cifra sale del repositorio del proyecto y debe ser la misma en español y en inglés.

## Qué no tocar
- El estilo Matrix.
- La línea entre `<!--live-->` y `<!--/live-->` de `assets/matrix.svg`: la escribe el script.
- Nunca van teléfonos, claves ni direcciones.
