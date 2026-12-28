# Flights Above (Vuelos encima)

App para el Kode Dot que muestra en directo los aviones que vuelan a tu alrededor: lista por distancia, vista de radar y ficha de cada vuelo: de dónde viene y adónde va, hora estimada de llegada, aerolínea, modelo, matrícula, altitud, velocidad, rumbo y hacia dónde mirar en el cielo. La interfaz está en inglés y en español. [Read in English](README.md).

*El código y la documentación de esta app los ha escrito Claude, un modelo de IA de Anthropic (Claude Opus 5.5), a petición y bajo la dirección del propietario del repositorio.*

## Ubicación: automática con un módulo GPS, manual sin él

El Kode Dot no tiene GPS propio. La app lee el receptor GNSS del módulo que haya en J3, sea cual sea de los dos:

- **F*CK**: a través de su SDK (kode-fck-sdk).
- **Mesh**: su receptor se lee directamente desde J3 (reset en el pin 1, NMEA en los pines 2 y 4). El SDK del Mesh exige otra versión del SDK de Kode que el del F*CK, así que los dos SDK no pueden ir en la misma app; para el receptor basta con su UART.

Cómo se comporta:

- **Al arrancar** busca un módulo unos segundos: primero el F*CK, luego el Mesh.
- **Con módulo**, usa su GPS y va directa a los vuelos que tienes encima.
- **Sin módulo**, usa la última ciudad elegida o abre el menú para elegirla a mano. BOT en esa pantalla se salta la espera.
- **Si conectas un módulo después**, toma el control, salvo que en esa sesión hayas elegido una ciudad a mano; «Usar GPS» en el menú vuelve a él.
- **Si lo desconectas** antes de tener posición, vuelve a la última ciudad; si ya tenía posición, se queda con la última conocida.

A mano:

- **Ciudades favoritas** (hasta 8): salen las primeras en «Elegir ciudad y favoritas». Para añadir o quitar una, pulsa **derecha** en la cruceta sobre la ciudad (en la lista o en los resultados de búsqueda) o toca el **+** / **\*** a la derecha de la fila.

- **Elegir ciudad**: unas 50 incluidas (capitales de provincia y algunas del extranjero), sin buscar nada.
- **Escribir ciudad**: teclado en pantalla; el nombre se busca en internet y eliges entre los resultados.

Recuerda la última ciudad, el radio, el idioma y la opción del LED.

## LED

En el menú, la fila **LED** (Si/No) hace que el LED se encienda en verde un momento cada vez que llegan datos nuevos (cada 15 s). Viene apagada por defecto.

## Versión

El título del menú muestra la versión de la app (por ejemplo `Vuelos encima v1.0.0`), para saber qué versión tienes instalada.

## Idiomas

La primera vez que se abre pregunta: ENG o ESP. La fila «Idioma» del menú lo cambia cuando quieras. La fuente solo tiene ASCII, así que el español va sin tildes. Los números siguen el idioma: 10.350 m y 4,2 km en español, 10,350 m y 4.2 km en inglés.

## Qué necesitas

- Un **Kode Dot** con kodeOS.
- **Wi-Fi**: la app usa la red que kodeOS tenga guardada (*Ajustes > Wi-Fi*).
- Para el GPS, un módulo **F*CK** o **Mesh** en J3. Mejor al aire libre o junto a una ventana; la primera posición en frío puede tardar minutos. Mientras, la pantalla dice cuántos satélites usa.

## Controles

| Botón | Qué hace |
|---|---|
| Cruceta arriba/abajo | Moverse por listas y menús; cambiar de página en la ficha |
| Cruceta izquierda/derecha | Radio, idioma y LED en el menú; lista y radar; avión anterior/siguiente en la ficha |
| **TOP** | Elegir / abrir |
| **BOT**, pulsación corta | Volver (en el menú: salir) |
| **BOT**, mantenido | Volver a kodeOS |
| Táctil | Tocar una fila, una tecla o un avión del radar; arrastrar para desplazar |

## Antigüedad del avión

Los servicios de vuelos no envían el año de fabricación, así que hace falta un archivo en el Dot que se prepara una vez en el PC:

1. Descarga la base de aviones de OpenSky (el CSV más reciente) en https://opensky-network.org/datasets/metadata/
2. Conviértela: `python tools/make_years_db.py el-archivo-descargado.csv` → crea `aircraft_years.bin`.
3. Cópiala al Dot: `python KodeOS/tools/kcli.py -p PUERTO file-put aircraft_years.bin /storage/aircraft_years.bin` (o `/sdcard/...` para la tarjeta SD).

Sin el archivo, «Antiguedad» muestra «-».

## Datos

- Aviones: [airplanes.live](https://airplanes.live/) (uso no comercial) y, si falla, [adsb.lol](https://adsb.lol/).
- Rutas (origen y destino): [adsbdb](https://www.adsbdb.com/), por indicativo. Es el horario habitual del vuelo, no su plan del día, así que a veces falla; si un avión lejano vuela en sentido contrario a su destino, la llegada sale como «?».
- Tiempo (temperatura en °C, viento en km/h y su dirección): [Open-Meteo](https://open-meteo.com/), en las coordenadas del aeropuerto de destino (ficha, página 1) y en las de la ubicación elegida (radar, bajo el nombre). Son datos de modelo, no observaciones del aeropuerto. Se guardan 15 minutos.
- Hora de llegada: la calcula la app con la distancia que le queda y su velocidad actual. No cuenta la aproximación ni las esperas, así que suele aterrizar unos minutos después.
- Nombre del lugar en el radar con GPS (localidad, ciudad o provincia y país, por ejemplo Valencia): [BigDataCloud](https://www.bigdatacloud.com/), solo con la posición GPS actual del propio Dot.
- Búsqueda de ciudades: [Open-Meteo Geocoding](https://open-meteo.com/en/docs/geocoding-api).

## Autoría

Flights Above la ha programado **Claude**, un modelo de IA de Anthropic (Claude Opus 5.5), en conversación con el propietario del repositorio, que decidió qué debía hacer la app, probó cada versión en un Kode Dot real y pidió cada cambio. Todo el código, los textos de la interfaz en los dos idiomas, el icono y esta documentación los ha hecho Claude.

## Licencia

- La app y el script de `tools/`: GPL-3.0 o posterior.
- Este manual, los esquemas y los ficheros STL: CC BY-NC-SA 4.0. Compártelos citando al autor y con la misma licencia, pero no los vendas.
